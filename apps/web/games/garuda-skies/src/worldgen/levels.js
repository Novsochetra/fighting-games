import { GRID } from '../config.js';

function halfPeaks(finer, width) {
  const level = new Float32Array(width * width);

  for (let y = 0; y < width; y++) {
    for (let x = 0; x < width; x++) {
      const corner = y * 2 * width * 2 + x * 2;
      const below = corner + width * 2;
      level[y * width + x] = Math.max(
        finer[corner],
        finer[corner + 1],
        finer[below],
        finer[below + 1],
      );
    }
  }

  return level;
}

function finestPeaks(surface, size) {
  const mask = size - 1;
  const finest = new Float32Array(size * size);

  for (let y = 0; y < size; y++) {
    const row = y * size;
    const below = ((y + 1) & mask) * size;
    for (let x = 0; x < size; x++) {
      const right = (x + 1) & mask;
      const low = Math.max(surface[row + x], surface[row + right]);
      finest[row + x] = Math.max(0, low, surface[below + x], surface[below + right]);
    }
  }

  return finest;
}

// The highest point of each cell, then of each four cells, and so on: a ray skips what is lower.
export function peakLevels(surface, size) {
  const levels = [finestPeaks(surface, size)];

  for (let width = size / 2; width >= 1; width /= 2) {
    levels.push(halfPeaks(levels[levels.length - 1], width));
  }

  return levels;
}

export const peaks = ({ surface }) => ({ levels: peakLevels(surface, GRID) });

function halve(finer, width, channels) {
  const level = new Float32Array(width * width * channels);
  const stride = width * 2 * channels;

  for (let y = 0; y < width; y++) {
    for (let x = 0; x < width * channels; x++) {
      const cell = Math.floor(x / channels);
      const corner = y * 2 * stride + cell * 2 * channels + (x % channels);
      const below = corner + stride;
      const sum = finer[corner] + finer[corner + channels] + finer[below] + finer[below + channels];
      level[y * width * channels + x] = sum / 4;
    }
  }

  return level;
}

// Averaged on the CPU: a half-float texture may not build its own smaller levels on every GPU.
export function averageLevels(finest, size, channels) {
  const levels = [finest];

  for (let width = size / 2; width >= 1; width /= 2) {
    levels.push(halve(levels[levels.length - 1], width, channels));
  }

  return levels;
}

export function heights({ surface, ground, shoreline }) {
  const finest = new Float32Array(GRID * GRID * 2);

  for (let index = 0; index < surface.length; index++) {
    finest[index * 2] = ground[index] < 0 ? ground[index] : surface[index];
    finest[index * 2 + 1] = shoreline[index];
  }

  return { levels: averageLevels(finest, GRID, 2) };
}
