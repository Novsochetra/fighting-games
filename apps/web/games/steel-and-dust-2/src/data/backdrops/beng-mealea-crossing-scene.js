import { laid, plate, standing } from './beng-mealea-layers.js';

// the great tower comes up out of the far shore as the raft goes over
const SHORE = [0.3, -80];
// the outer gate and the tree that holds it, from the edge of their quay on: the two scenes meet behind its
// trunk, open water on this side of it, the jungle on the other
const QUAY = 777;
const GATE = 918;

// the causeway's own morning, over open water and past its sunbeams. Every strip of it goes faster than the one behind it
export const CROSSING_SCENE = {
  cutAt: GATE,
  cutFades: true,
  plate: plate('crossing-sky'),
  grade: { sun: ['morningRim', 0.04, 'left'] },
  layers: [
    laid('moat-clouds', 0.06, -40, { once: false, drift: 0.03 }),
    laid('crossing-shore', ...SHORE),
    laid('crossing-mirror', ...SHORE, {
      order: 0.31,
      ripple: { top: 160, amount: 1, period: 110 },
    }),
    standing('crossing-mid', 0.55, -190, { ripple: { top: 176, amount: 1, period: 80 } }),
    standing('crossing-gate', 1, QUAY, { fade: false, uncut: true, order: 2 }),
  ],
  fronts: [],
};
