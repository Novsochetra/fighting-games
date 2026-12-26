import { plate } from './beng-mealea-layers.js';
import { HER_MIST, ONCE_SHE_IS_HOME, WHILE_LAMPS_BURN } from './beng-mealea-sanctuary-air.js';

// the court is one screen and the camera holds still over it: the sky, the far tower and the mist are one
// picture (bm_new_court_view.py), and all that stands before them is painted with the road (`heap-road`)
export const SANCTUARY_SCENE = {
  plate: plate('heap-view', { shiftX: -18 }),
  grade: {
    phaseTwo: { multiply: ['blue', 0.3] },
    courtDusk: ['lampless', 0.2],
  },
  layers: [],
  fronts: [],
  whileLit: WHILE_LAMPS_BURN,
  phaseTwo: HER_MIST,
  afterBoss: ONCE_SHE_IS_HOME,
};
