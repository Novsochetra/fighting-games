import { PUFF_CELL, PUFF_GRID } from '../config.js';
import { TAU, clamp } from '../lib/scalar.js';
import { seededRandom } from '../lib/random.js';
import { averageLevels, peakLevels } from './levels.js';
import { noise } from './noise.js';
import { sweepShadow } from './shadow.js';

const MASK = PUFF_GRID - 1;
const FIELDS = 11;
const at = (tops, x, y) => tops[(y & MASK) * PUFF_GRID + (x & MASK)];

function stampPuff(tops, { x, y, radius, center }) {
  const reach = radius / PUFF_CELL;

  for (let cellY = Math.ceil(y - reach); cellY <= y + reach; cellY++) {
    for (let cellX = Math.ceil(x - reach); cellX <= x + reach; cellX++) {
      const gap = Math.hypot(cellX - x, cellY - y) * PUFF_CELL;
      const top = center + Math.sqrt(Math.max(0, radius * radius - gap * gap));
      const index = (cellY & MASK) * PUFF_GRID + (cellX & MASK);
      if (gap < radius && top > tops[index]) {
        tops[index] = top;
      }
    }
  }
}

function stampBuds(tops, random, puff) {
  for (let i = 0; i < 4; i++) {
    const turn = random() * TAU;
    const tilt = 0.3 + random() * 0.7;
    const reach = (puff.radius * tilt) / PUFF_CELL;
    stampPuff(tops, {
      x: puff.x + Math.cos(turn) * reach,
      y: puff.y + Math.sin(turn) * reach,
      radius: puff.radius * (0.3 + random() * 0.26),
      center: puff.center + puff.radius * Math.sqrt(1 - tilt * tilt * 0.92) * 0.74,
    });
  }
}

function stampCloud(tops, random, { x, y, width }) {
  const lean = random() * TAU;
  const count = Math.round(9 + width / 14);

  for (let i = 0; i < count; i++) {
    const angle = random() * TAU;
    const reach = Math.sqrt(random()) * width;
    const alongX = Math.cos(angle) * reach * 1.45;
    const alongY = Math.sin(angle) * reach * 0.85;
    const middle = 1 - reach / width;
    const radius = (0.15 + middle * 0.34 + random() * 0.16) * width;
    const puff = {
      x: x + (alongX * Math.cos(lean) - alongY * Math.sin(lean)) / PUFF_CELL,
      y: y + (alongX * Math.sin(lean) + alongY * Math.cos(lean)) / PUFF_CELL,
      radius,
      center: middle * width * 0.3 - radius * 0.3,
    };
    stampPuff(tops, puff);
    stampBuds(tops, random, puff);
  }
}

// Puff rims drop straight down; softened, their outline follows a curve, not the grid's squares.
function soften(tops) {
  const result = new Float32Array(tops.length);

  for (let y = 0; y < PUFF_GRID; y++) {
    for (let x = 0; x < PUFF_GRID; x++) {
      const corners =
        at(tops, x - 1, y - 1) +
        at(tops, x + 1, y - 1) +
        at(tops, x - 1, y + 1) +
        at(tops, x + 1, y + 1);
      const sides =
        at(tops, x, y - 1) + at(tops, x, y + 1) + at(tops, x - 1, y) + at(tops, x + 1, y);
      result[y * PUFF_GRID + x] = (corners + sides * 2 + at(tops, x, y) * 4) / 16;
    }
  }

  return result;
}

function facingSun(tops, x, y, sun) {
  const slopeX = (at(tops, x + 1, y) - at(tops, x - 1, y)) / (2 * PUFF_CELL);
  const slopeY = (at(tops, x, y + 1) - at(tops, x, y - 1)) / (2 * PUFF_CELL);

  return (sun.y - slopeX * sun.x - slopeY * sun.z) / Math.hypot(1, slopeX, slopeY);
}

function shadeClouds(tops, sun) {
  const sunlit = sweepShadow({ surface: tops, size: PUFF_GRID, cell: PUFF_CELL, sun, soft: 14 });
  const surface = new Float32Array(PUFF_GRID * PUFF_GRID * 2);

  for (let y = 0; y < PUFF_GRID; y++) {
    for (let x = 0; x < PUFF_GRID; x++) {
      const index = y * PUFF_GRID + x;
      const facing = clamp(0.22 + facingSun(tops, x, y, sun) * 0.82, 0, 1);
      const direct = facing * (0.36 + (0.64 * sunlit[index]) / 255);
      const height = clamp(tops[index] / 320, 0, 1);
      surface[index * 2] = tops[index];
      surface[index * 2 + 1] = clamp(direct * 0.86 + height * 0.16, 0, 1);
    }
  }

  return averageLevels(surface, PUFF_GRID, 2);
}

export function clouds({ recipe }) {
  const { chance, narrow, wide, crowding } = recipe.clouds;
  const tops = new Float32Array(PUFF_GRID * PUFF_GRID);
  const random = seededRandom(4242);

  for (let y = 0; y < FIELDS; y++) {
    for (let x = 0; x < FIELDS; x++) {
      const crowd = noise((x / FIELDS) * 3 + 0.4, (y / FIELDS) * 3 + 0.4, 3, 88);
      const width = narrow + random() ** 2 * wide + Math.max(0, crowd) * crowding;
      const spot = {
        x: ((x + random()) / FIELDS) * PUFF_GRID,
        y: ((y + random()) / FIELDS) * PUFF_GRID,
        width,
      };
      if (random() < chance + crowd * 1.1) {
        stampCloud(tops, random, spot);
      }
    }
  }

  const rounded = soften(soften(tops)).map((height) => height * 0.82);

  return {
    tops: rounded,
    surface: shadeClouds(rounded, recipe.sun),
    peaks: peakLevels(rounded, PUFF_GRID),
  };
}
