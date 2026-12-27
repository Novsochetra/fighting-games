import {
  AFTERNOON,
  LAKE_BED_LAYERS,
  LATER_SKIES,
  NEAR_WATER,
} from './preah-khan-baray-afternoon.js';
import { BARAY_AIR, FAR_DEVILS } from './preah-khan-baray-air.js';
import { layer, lying } from './preah-khan-baray-layer.js';

// the face tower stands as many columns farther on as the temple needs to be alone with the sun, comes in by the walk, whole
// from its first stone, and is on its own column by the time the wall begins. The tail of its wall goes while the wall
// zone's old wall hides it, before the open notch comes up to it
const STUNG_ROLLS = [
  [705, 94],
  [1660, 0],
];
const STUNG_GONE = [2014, 2034];

// this sky turns into the wall's, which has a sun of its own, while the landing hides all that is under it; it has turned
// before the wall zone begins
const SKY_TURN = [1420, 1660];

export const BARAY_SCENE = {
  // the sun is painted in
  plate: AFTERNOON,
  later: LATER_SKIES,
  grade: { multiply: ['barayWash', 0.14], sun: ['baraySun', 0.08], sunAt: 93 },
  layers: [
    layer('far-bed', 0.14, 0, { fadeIn: [-330, -230], devils: FAR_DEVILS }),
    // the wall zone's face tower as well: one picture, whole over both
    lying('baray-stung', 0.35, 487, { rolls: STUNG_ROLLS, fadeOut: STUNG_GONE }),
    layer('near-bed', 0.4, 0),
    // what fell off the tower's wall lies on this mud, before its foot
    layer('tower-stones', 0.4, 700),
    ...LAKE_BED_LAYERS,
  ],
  fronts: NEAR_WATER,
  ambient: BARAY_AIR,
  airBlend: 160,
  // the plains change on one line behind the ruined hall beside the thorn, whose stones hide both ends
  ...{ cutAt: 1850, cutGrain: true, skyTurn: SKY_TURN },
};
