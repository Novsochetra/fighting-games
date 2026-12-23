import { laid, plate, standing } from './beng-mealea-layers.js';

// what plays over a layer (layer-flows.js): its frames side by side in `moat-<name>-flow.png`
const playing = (name, period, [x, y]) => ({
  flow: { name: `moat-${name}-flow`, frames: 4, period, x, y },
});

// the far shore goes by fast enough that the great tower has gone and the last one has come before he is
// at the ferry; its foot goes up a little on the way, to the line the crossing's shore stands on
const SHORE = [0.2, -36];
const RISES = { sinkY: -12 };

// a fig stands behind the landing stage from the water to the top of the screen: the temple across the moat
// ends behind its trunk, and the open water begins on its other side (bm_scene_causeway_fig.py)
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
    laid('moat-shore', ...SHORE, { ...RISES, ...playing('shore', 26, [320, 14]) }),
    laid('moat-mirror', ...SHORE, {
      ...RISES,
      order: 0.21,
      ripple: { top: 154, amount: 1, period: 110 },
      ...playing('mirror', 13, [150, 156]),
    }),
    standing('moat-mist', 0.24, 0, { once: false, drift: 0.17 }),
    standing('moat-isles', 0.3, -110),
    standing('moat-mist-low', 0.42, -300, { once: false, drift: -0.11 }),
    standing('moat-grove', 0.6, -200, playing('grove', 24, [63, 46])),
    standing('moat-under', 0.92, -276),
    standing('moat-fig', 1, FERRY_FIG - 140, { fade: false, uncut: true, order: 2 }),
  ],
  // the plants before the road bend in the wind, so they are loops (beng-mealea-causeway-moving.js)
  fronts: [],
};
