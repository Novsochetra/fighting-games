import { archOf } from '../hollow-shapes.js';
import { gridOf } from './25-neak-pean-grid.js';

const { at } = gridOf(4);

// the roof's blocks go up past the screen's top
const SKY = 216;

// the roof comes down and opens in steps of its own, [from block, to block, its underside's rise]:
// open where the day falls in, over the landing, the sump, the root hall and the well
export const CONDUIT_ROOF = [
  [-19, -1, 152],
  [-1, 0, 160],
  [0, 1, 176],
  [6, 7, 176],
  [7, 8, 160],
  [8, 9, 144],
  [9, 11, 128],
  [11, 12, 136],
  [12, 14, 152],
  [14, 17, 160],
  [17, 18, 144],
  [18, 20, 128],
  [20, 21, 144],
  [21, 22, 168],
  [25, 26, 176],
  [26, 27, 160],
  [27, 28, 136],
  [28, 29, 112],
  [29, 30, 96],
  [30, 34, 88],
  [34, 35, 104],
  [35, 36, 136],
  [36, 37, 152],
  [37, 38, 176],
  [43, 44, 176],
  [44, 45, 160],
  [45, 47, 144],
  [47, 48, 152],
  [48, 49, 136],
  [49, 51, 120],
  [51, 52, 136],
  [52, 55, 160],
  [55, 57, 144],
  [57, 61, 160],
  [61, 62, 144],
  [62, 63, 136],
].map(([from, to, rise]) => [at(from), at(to), SKY, rise, { solid: true }]);

// arches under the floors, the old drain running on below them: under the landing, under the vault,
// and two under the root hall that do not match
export const CONDUIT_HOLLOWS = [
  ...archOf(at(-3), at(3), { spring: 8, crown: 32 }),
  ...archOf(at(9), at(16), { spring: 0, crown: 16 }),
  ...archOf(at(36), at(41), { spring: 8, crown: 24 }),
  ...archOf(at(44), at(48), { spring: 0, crown: 24 }),
];
