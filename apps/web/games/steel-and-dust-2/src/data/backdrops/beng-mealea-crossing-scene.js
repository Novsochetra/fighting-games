import { laid, plate, standing } from './beng-mealea-layers.js';

const ripple = (top, period, amount = 1) => ({ ripple: { top, amount, period } });

// what plays over a layer (layer-flows.js): its frames side by side in `crossing-<name>-flow.png`
const playing = (name, frames, period, [x, y]) => ({
  flow: { name: `crossing-${name}-flow`, frames, period, x, y },
});

// the outer gate stands on the middle of the road to the field, and the two scenes meet behind it: open
// water on this side of it, the trees on the other. The end post of its wall and the root over it are
// what he sees of it from the raft (bm_scene_crossing_landmark.py)
const GATE = 918;

// the temple stands far behind the shore and hardly moves, so it can grow where it is: it plays over the
// wood behind it, each frame the whole ruin from a little nearer, as the camera goes from one of these
// places of the zone to the other
const GROWS = { name: 'crossing-temple-flow', frames: 18, rows: 3, along: [0, 262], x: 140, y: 17 };

// cut by concepts/stages/beng-mealea/scripts/bm_scene_crossing.py. The sky's far flock and the
// temple's gold on the water are frames over the clouds and the sun's road. Every strip of water goes
// faster than the one behind it
export const CROSSING_SCENE = {
  cutAt: GATE,
  cutFades: true,
  plate: plate('crossing-sky', { shiftX: -8 }),
  // an hour later than the causeway: the sun is up over the water, and warmer on it
  grade: { multiply: ['gold', 0.18], sun: ['goldRim', 0.12, 'left'] },
  layers: [
    // they go with the wind, so slowly that one has to look twice
    laid('crossing-clouds', 0.04, -36, {
      drift: 0.025,
      ...playing('clouds', 4, 11, [186, 48]),
    }),
    laid('crossing-temple', 0.05, 0, { flow: GROWS }),
    // the smoke stands in the sky between the great tower and the lesser one, however large they are
    laid('crossing-wood', 0.03, 0, playing('wood', 8, 9, [292, 56])),
    // the morning's mist goes by at the temple's foot, behind the shore's trees and the still mist there
    laid('crossing-mist', 0.12, 0, { offsetY: 92, drift: 0.07 }),
    laid('crossing-shore', 0.36, -124, {
      ...ripple(157, 90),
      ...playing('shore', 4, 38, [92, 60]),
    }),
    // the sun's road and the temple's gold lie over what the shore mirrors
    laid('crossing-glitter', 0.03, -12, {
      offsetY: 143,
      order: 0.37,
      ...playing('glitter', 4, 10, [0, 0]),
    }),
    standing('crossing-mid', 0.58, -200, {
      ...ripple(176, 70),
      ...playing('sampan', 4, 34, [92, 144]),
    }),
    standing('crossing-near', 0.8, -276, {
      ...ripple(190, 80),
      ...playing('palms', 4, 26, [909, 14]),
    }),
    standing('crossing-gate', 1, GATE - 182, { fade: false, uncut: true, order: 2 }),
  ],
  fronts: [],
};
