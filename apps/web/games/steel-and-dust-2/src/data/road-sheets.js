import { FALSE_NAGA_FX_SPRITES } from './false-naga-fx-sprites.js';
import { KRUT_FX_SPRITES } from './fx-sprites-krut.js';
import { ROAD_SHOT_FX_SPRITES } from './fx-sprites-road-shots.js';
import { STEP_FX_SPRITES } from './fx-sprites-steps.js';
import { GALLOP_BOATS } from './gallop-boats.js';
import { NEAK_PEAN_SPRITES } from './neak-pean-sprites.js';
import { picturesUnder, PREAH_KHAN_BOATS } from './preah-khan-boats.js';

// of the strips of what is thrown, the bomber's pot and its flames are drawn on other roads too
// (`shotLook` on a mission), and the knife and the reeds are Neak Pean's
const NOT_PREAH_KHANS = new Set(['pkPot', 'pkFlame', 'pkEmber', 'npKnife', 'npReed']);

// the small blast of the False Naga's plates is the Pressure King's bombs' too
const NOT_NEAK_PEANS = new Set(['falseNagaFlash']);

const PREAH_KHAN_FX = [
  'pkKeg',
  ...Object.keys({ ...ROAD_SHOT_FX_SPRITES, ...KRUT_FX_SPRITES, ...STEP_FX_SPRITES }),
].filter((name) => !NOT_PREAH_KHANS.has(name));

const PREAH_KHAN_PROPS = [
  ...['pkBreakables', 'pkFence', 'pkGate', 'pkPlanks', 'pkTorn', 'pkSlab', 'pkSlabB'],
  ...['pkFerryPostNear', 'pkFerryPostFar'],
];

// the sheets that one road alone draws, by its theme and of every kind (effects, props, boats, lake):
// the other roads need not hold them. A door is none of these, as the next road starts at it
export const ROAD_SHEETS = {
  neakPean: [
    ...Object.keys(NEAK_PEAN_SPRITES),
    ...Object.keys(GALLOP_BOATS),
    ...Object.keys(FALSE_NAGA_FX_SPRITES),
    ...['jadeSplash', 'npKnife', 'npReed'],
  ].filter((name) => !NOT_NEAK_PEANS.has(name)),
  preahKhan: [
    ...PREAH_KHAN_FX,
    ...PREAH_KHAN_PROPS,
    ...Object.keys(PREAH_KHAN_BOATS),
    ...new Set(picturesUnder(PREAH_KHAN_BOATS)),
  ],
};
