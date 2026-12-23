import { laid, plate } from './beng-mealea-layers.js';
import { HER_MIST, ONCE_SHE_IS_HOME, WHILE_LAMPS_BURN } from './beng-mealea-sanctuary-air.js';

// the court is one screen and the camera holds still over it, so every plane is laid out for that one
// view (concepts/stages/beng-mealea/scripts/bm_scene_sanctuary.py), 16 px wider on either side
const plane = (name, parallax, extra) => laid(name, parallax, -16, extra);

// a strip as long as it takes to come round to its own beginning, for ever on its way
const drifting = (name, parallax, drift) => laid(name, parallax, -40, { once: false, drift });

// a crown leans with the air over it, the more the higher its leaves
const swaying = (foot, lean, period) => ({ plume: { foot, lean, sway: 1.1, period } });

export const SANCTUARY_SCENE = {
  plate: plate('heap-sky'),
  grade: {
    multiply: ['blue', 0.1],
    phaseTwo: { multiply: ['blue', 0.3] },
    // so her hair, as blue as the shrine, parts from it
    courtDusk: ['lampless', 0.32],
  },
  layers: [
    drifting('heap-clouds', 0.05, 0.02),
    // of all on it only the tallest crown stands over that row
    plane('heap-far', 0.2, swaying(58, -2, 700)),
    drifting('heap-mist-far', 0.3, 0.12),
    plane('heap-near', 0.45, { ride: false }),
    plane('heap-crown-left', 0.46, { ride: false, ...swaying(96, 2, 460) }),
    plane('heap-fig', 0.47, { ride: false, ...swaying(84, -2, 540) }),
    drifting('heap-mist-near', 0.5, -0.19),
  ],
  // rooted under the screen's edge, so what shows of it all moves
  fronts: [plane('heap-front', 1.15, { plume: { foot: 216, lean: 0, sway: 6, period: 520 } })],
  whileLit: WHILE_LAMPS_BURN,
  phaseTwo: HER_MIST,
  afterBoss: ONCE_SHE_IS_HOME,
};
