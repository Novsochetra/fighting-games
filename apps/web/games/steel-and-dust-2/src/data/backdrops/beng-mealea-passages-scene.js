import { laid, plate, standing } from './beng-mealea-layers.js';

// under the vaults: through the holes in the gallery's own wall the court, the gallery across it and
// the shaft of the hoist. The wall stands where the road does, so its bays, its broken ends and the
// light on it (`pass-shade`) belong to the ground before them
// each goes on so far over the screen's top and under its foot, for when the ground shakes
const SHAKEN = { offsetY: -8 };

export const PASSAGES_SCENE = {
  plate: plate('pass-sky'),
  grade: { multiply: ['slate', 0.08] },
  layers: [
    laid('pass-far', 0.45, -106, SHAKEN),
    laid('pass-mid', 0.78, -184, SHAKEN),
    standing('pass-wall', 1, -150, SHAKEN),
  ],
  fronts: [standing('pass-front', 1.3, 0)],
};
