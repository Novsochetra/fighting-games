import { laid, plate, standing } from './beng-mealea-layers.js';

// the drowned temple goes by slowly: he sees all of it from the bank to the gate house
const SHORE = [0.2, -36];

// a fig stands behind the landing stage from the water to the top of the screen: the temple across the moat
// ends behind its trunk, and the open water begins on its other side
const FERRY_FIG = 1100;

// morning, washed clean: the whole fallen temple across the water. The clouds go with the wind, so
// slowly that one has to look twice
export const CAUSEWAY_SCENE = {
  cutAt: FERRY_FIG,
  cutFades: true,
  plate: plate('moat-sky'),
  grade: { sun: ['morningRim', 0.04, 'left'] },
  layers: [
    laid('moat-clouds', 0.06, -40, { once: false, drift: 0.03 }),
    laid('moat-shore', ...SHORE),
    laid('moat-mirror', ...SHORE, {
      order: 0.21,
      ripple: { top: 160, amount: 1, period: 110 },
    }),
    standing('moat-fig', 1, FERRY_FIG - 146, { fade: false, uncut: true, order: 2 }),
  ],
  fronts: [],
};
