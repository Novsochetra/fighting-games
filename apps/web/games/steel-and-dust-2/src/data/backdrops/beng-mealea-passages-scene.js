import { plate } from './beng-mealea-layers.js';

// under the vaults: through the bays in the wall, which is painted with the road (`pass-road`), the great hall
// behind them, and at its end the inner temple
export const PASSAGES_SCENE = {
  // a plate drifts from the middle of the ride before its zone on: 68 of it are gone as the zone starts
  plate: plate('pass-hall', { parallax: 0.45, shiftX: 68 - 150 }),
  grade: {},
  layers: [],
  fronts: [],
};
