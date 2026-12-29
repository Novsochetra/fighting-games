import { gridOf } from './26-phnom-banan-grid.js';

const { spans } = gridOf(4);

const SKY = 216;

// the Deep's roof, [from block, to block, its underside's rise]: open over the landing, where the one
// shaft of light comes down the broken floor, and over the hoist, up the chimney
export const DEEP_ROOF = spans(
  [
    [-19, -1, 152],
    [-1, 0, 168],
    [5, 6, 176],
    [6, 8, 160],
    [8, 13, 144],
    [13, 17, 152],
    [17, 20, 136],
    [20, 22, 160],
    [22, 30, 176],
    [30, 32, 168],
    [32, 38, 152],
    [38, 41, 136],
    [41, 45, 144],
    [45, 51, 128],
    [51, 55, 144],
    [55, 58, 168],
    [58, 62, 176],
    [62, 64, 168],
    [64, 65, 176],
  ].map(([from, to, rise]) => [from, to, SKY, rise, { solid: true }]),
);
