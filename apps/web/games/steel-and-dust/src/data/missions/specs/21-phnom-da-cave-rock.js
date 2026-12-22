import { gridOf } from './21-phnom-da-grid.js';

const { at } = gridOf(4);

// the roof's blocks go up past the screen's top
const SKY = 216;

// the roof comes down and opens in steps of its own, [from block, to block, its underside's rise]:
// open over the landing and the hoist, a dome over the cell, lowest over the squeeze, and a hole to
// the sky over the great chamber's floor (b 54 to 58)
export const CAVE_ROOF = [
  [7, 9, 160],
  [9, 10, 144],
  [10, 12, 128],
  [12, 14, 136],
  [16, 18, 152],
  [18, 19, 168],
  [19, 20, 160],
  [20, 21, 168],
  [21, 22, 152],
  [22, 24, 144],
  [24, 25, 152],
  [25, 26, 168],
  [26, 28, 176],
  [30, 31, 176],
  [31, 32, 168],
  [32, 33, 160],
  [33, 34, 144],
  [34, 35, 128],
  [35, 36, 112],
  [36, 37, 96],
  [37, 38, 88],
  [38, 41, 72],
  [41, 42, 80],
  [42, 43, 96],
  [43, 44, 104],
  [44, 45, 128],
  [45, 46, 144],
  [46, 47, 152],
  [47, 48, 168],
  [48, 50, 160],
  [50, 52, 152],
  [52, 54, 160],
  [58, 59, 144],
  [59, 60, 136],
  [60, 61, 152],
  [68, 69, 152],
  [69, 71, 160],
].map(([from, to, rise]) => [at(from), at(to), SKY, rise, { solid: true }]);

// where the ground ends in the air over the water, [from block, to block, its underside's rise]
export const CAVE_HOLLOWS = [
  [-9, 1, 24],
  [1, 3, 32],
  [3, 4, 16],
  [8, 9, 0],
  [9, 11, 16],
  [11, 12, 8],
  [26, 27, 24],
  [27, 30, 32],
  [32, 33, 24],
  [33, 35, 32],
  [44, 46, 8],
  [47, 48, 32],
  [48, 50, 48],
  [50, 51, 56],
  [51, 54, 64],
  [56, 58, 32],
  [58, 60, 24],
  [60, 61, 8],
  [63, 64, 32],
  [64, 67, 40],
  [67, 69, 24],
].map(([from, to, rise]) => [at(from), at(to), rise]);
