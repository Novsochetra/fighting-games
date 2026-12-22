import { CELL, GRID, TILE } from '../../src/config.js';

// Stub lands use plain arithmetic only, so they stand the same height on every processor.
const wave = (place, size) => Math.abs(((((place % size) + size) % size) / size) * 2 - 1);

export const flatLand = (tall = 0) => ({ height: () => tall, isWater: () => tall <= 0 });

export function hillLand(tall = 500) {
  const height = (x, deep) => Math.max(0, wave(x, TILE / 8) * wave(deep, TILE / 6) - 0.25) * tall;

  return { height, isWater: (x, deep) => height(x, deep) <= 0 };
}

export function ridgeLand({ from, upto, tall }) {
  const height = (_x, deep) => (deep >= from && deep < upto ? tall : 2);

  return { height, isWater: () => false };
}

export function landArrays(heightOfCell) {
  const solid = new Float32Array(GRID * GRID);
  const shoreline = new Float32Array(GRID * GRID);

  for (let row = 0; row < GRID; row++) {
    for (let column = 0; column < GRID; column++) {
      const height = heightOfCell(column * CELL, row * CELL);
      solid[row * GRID + column] = height;
      shoreline[row * GRID + column] = height > 0 ? CELL : -CELL;
    }
  }

  return { solid, shoreline };
}
