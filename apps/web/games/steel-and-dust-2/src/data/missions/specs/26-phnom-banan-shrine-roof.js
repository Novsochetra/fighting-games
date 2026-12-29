import { archOf } from '../hollow-shapes.js';
import { gridOf } from './26-phnom-banan-grid.js';

const { at, spans } = gridOf(0);

// the roof's blocks go up past the screen's top
const SKY = 216;

// the roof comes down and opens in steps of its own, [from block, to block, its underside's rise]:
// painted with the cliff before block 6, and open where the day falls in, over the terraces and the
// drip shrine
export const SHRINE_ROOF = spans(
  [
    [6, 9, 160],
    [9, 11, 152],
    [11, 14, 144],
    [14, 16, 160],
    [16, 18, 176],
    [27, 28, 176],
    [28, 30, 160],
    [30, 33, 144],
    [33, 35, 136],
    [35, 37, 152],
    [37, 38, 168],
    [46, 47, 168],
    [47, 50, 152],
    [50, 52, 136],
    [52, 54, 120],
    [54, 56, 104],
    [56, 60, 80],
    [60, 61, 104],
    [61, 64, 128],
    [64, 68, 144],
    [68, 72, 128],
  ].map(([from, to, rise]) => [from, to, SKY, rise, { solid: true }]),
);

// where the ground is a painting of its own up to the walk line, [from block, to block, its rise]:
// the cliff's rock at the mouth, and the rimstone terraces with the step up to them
export const PAINTED_GROUND = spans([
  [-8, -7, 72],
  [1, 6, 64],
  [6, 7, 48],
  [7, 8, 24],
  [15, 16, 32],
  [16, 19, 64],
  [19, 21, 48],
  [21, 24, 32],
  [24, 26, 16],
  [26, 30, 0],
]);

// the floor is thin over a lower gallery, seen in three broad arches: under the fight floor, under the
// drip shrine's dais, and under the diggers' boards
export const LOWER_GALLERY = [
  ...archOf(at(31), at(37), { spring: -24, crown: -16 }),
  ...archOf(at(39), at(48), { spring: -16, crown: -8 }),
  ...archOf(at(61), at(71), { spring: -8, crown: 8 }),
];
