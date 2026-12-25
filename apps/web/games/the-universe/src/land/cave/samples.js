import { BLOCK, VOXEL } from './cave-shape.js';
import { caveSpace } from './field.js';

export const SIDE = BLOCK + 2;
export const STEPS = [1, SIDE, SIDE * SIDE];

const EDGES = [0, 1, 2, 3, 4, 5, 6, 7].flatMap((corner) =>
  [0, 1, 2].filter((axis) => !(corner & (1 << axis))).map((axis) => [corner, corner | (1 << axis)]),
);
const cornerAt = (corner) => [corner & 1, (corner >> 1) & 1, corner >> 2];
const cornerStep = (corner) =>
  cornerAt(corner).reduce((sum, on, axis) => sum + on * STEPS[axis], 0);
const CORNER_STEPS = [0, 1, 2, 3, 4, 5, 6, 7].map(cornerStep);

export function sampleBlock(plan, grid, corner) {
  const samples = new Float32Array(SIDE ** 3);
  let id = 0;
  let isMixed = false;

  for (let layer = -1; layer <= BLOCK; layer++) {
    for (let j = -1; j <= BLOCK; j++) {
      for (let i = -1; i <= BLOCK; i++) {
        const space = caveSpace(
          plan,
          grid.at([corner[0] + i * VOXEL, corner[1] + j * VOXEL, corner[2] + layer * VOXEL]),
        );
        isMixed ||= space > 0 !== samples[0] > 0 && id > 0;
        samples[id++] = space;
      }
    }
  }

  return isMixed ? samples : null;
}

export function crossing(samples, sample) {
  const sum = [0, 0, 0];
  let count = 0;

  for (const [one, other] of EDGES) {
    const [from, to] = [samples[sample + CORNER_STEPS[one]], samples[sample + CORNER_STEPS[other]]];
    if (from > 0 !== to > 0) {
      const share = from / (from - to);
      const [start, end] = [cornerAt(one), cornerAt(other)];
      sum.forEach((_, axis) => {
        sum[axis] += start[axis] + (end[axis] - start[axis]) * share;
      });
      count++;
    }
  }

  return count ? sum.map((part) => part / count) : null;
}
