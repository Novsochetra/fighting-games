import { CAMP_DRESS, STAGE_DRESS } from './24-beng-mealea-causeway-camp.js';

// what is left of the naga rail behind the road, all of it gone where the raiders dragged their sledge through:
// the great hood looks out over the bank
const RAIL = [[66, 'moat-hood-great', 'behind']];

const STAIR = [[118, 'moat-new-fern-0']];

const BREACH = [
  [338, 'moat-kingfisher'],
  [398, 'egret-off', 'top'],
];

// the candles somebody has lit this morning in its middle bay are part of the road's own picture
const GATE_HOUSE = [
  [518, 'dove-off', 'top'],
  [598, 'squirrel', 'top'],
];

export const CAUSEWAY_DRESS = [
  // the stones of the whole road, before all that stands on them
  [-300, 'moat-road'],
  ...RAIL,
  ...STAIR,
  ...BREACH,
  ...GATE_HOUSE,
  ...CAMP_DRESS,
  ...STAGE_DRESS,
];
