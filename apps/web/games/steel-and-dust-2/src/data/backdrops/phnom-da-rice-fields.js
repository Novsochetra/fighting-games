import { gridOf } from '../missions/specs/21-phnom-da-grid.js';

const { at } = gridOf(4);

// young rice standing in the nearest water, no two stretches of it alike
export const ROWS = [
  [-150, 209, 'long', 9, true],
  [at(3), 211, 'short', 7, true],
  [at(9), 205, 'thin', 12, true],
  [at(17) + 6, 209, 'long', 3],
  [at(33), 206, 'thick', 8, true],
  [at(38), 212, 'short', 5],
  [at(45), 207, 'thin', 2],
  [at(56), 210, 'long', 6, true],
  [at(66), 206, 'short', 11],
].map(([x, foot, name, phase, flip = false]) => ({
  frames: [0, 1, 2, 1].map((frame) => `dress/fields-rows-${name}-${frame}`),
  x,
  foot,
  flip,
  period: 18,
  phase,
}));

// the causeway's near piles broken up in the flood, and the rings about them
export const PILES = {
  frames: [0, 1, 2, 3].map((frame) => `dress/fields-piles-${frame}`),
  x: -117,
  y: 0,
  period: 12,
  onWater: true,
};

// the flood against the landing's turfed lip
export const LIP = {
  frames: [0, 1, 2, 3].map((frame) => `dress/fields-bund-foam-${frame}`),
  x: -40,
  y: 0,
  period: 15,
  onWater: true,
};

// two low banks of young rice in the water before the landing, a step under its path
export const LEDGES = [
  [-222, 213, 'mid', 3],
  [-36, 215, 'long', 11],
].map(([x, foot, name, phase]) => ({
  frames: [0, 1, 2, 1].map((frame) => `dress/fields-ledge-${name}-${frame}`),
  x,
  foot,
  period: 18,
  phase,
}));
