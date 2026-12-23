import { CAMP_DRESS, STAGE_DRESS } from './24-beng-mealea-causeway-camp.js';
import { riseAt, TERRACE } from './24-beng-mealea-causeway-stones.js';

// what is left of the naga rail behind the road, all of it gone where the raiders dragged their sledge through:
// the great hood looks out over the bank, the last one over their camp
const RAIL = [
  [66, 'moat-hood-great', 'behind'],
  [119, 'moat-rail-right', 'behind'],
  [684, 'moat-hood-right', 'behind'],
];

// the village still looks after its spirit house, under the great tree
const BANK = [
  [-155, 'moat-fern-0'],
  [-124, 'moat-lotus-bowl'],
  [-102, 'moat-spirit-house'],
  [-86, 'moat-marigolds'],
  [-66, 'moat-candles-low'],
  [-34, 'moat-grass-0'],
];

const STAIR = [
  [9, 'moat-grass-1'],
  // on the stair, clear of where his way up is barred: a fighter before the hood has only stone behind him
  [28, 'moat-tray'],
  [68, 'moat-garland-faded', 9],
  [106, 'moat-leaves-1'],
];

// the raiders sleep where the slabs have sunk, out of the wind
const SUNKEN_BAY = [
  [182, 'moat-mats'],
  [238, 'moat-fern-1'],
];

const SLEDGE = [
  [318, 'moat-tool-bag'],
  [334, 'moat-chips-0'],
];

const BREACH = [
  [338, 'moat-kingfisher'],
  [398, 'egret-off', 'top'],
];

// how far a piece on the terrace stands over the floor of the vault under it
const FIRST = 4;
const onTerrace = (x, name, over = 0) => [x, name, TERRACE[2] - riseAt((x - FIRST) / 16) + over];

// in the middle bay of the gate house somebody has lit candles this morning; the marigolds over them hang before
// its beam, so they are air (GARLAND in beng-mealea-causeway-moving.js)
const GATE_HOUSE = [
  onTerrace(508, 'moat-leaves-0'),
  [518, 'dove-off', 'top'],
  onTerrace(556, 'moat-offering'),
  onTerrace(600, 'moat-lotus-bowl'),
  [598, 'squirrel', 'top'],
  onTerrace(583, 'moat-snail'),
  [677, 'moat-garland-short', 5],
];

// under it, a raider's lamp in a niche: what he keeps there, and what the moat does
const VAULTS = [
  [520, 'moat-mushrooms-0'],
  [641, 'moat-stones-0'],
  [652, 'moat-fern-1'],
];

const STEPS_DOWN = [[701, 'moat-finial']];

export const CAUSEWAY_DRESS = [
  // the stones of the whole road, before all that stands on them
  [-300, 'moat-road'],
  ...RAIL,
  ...BANK,
  ...STAIR,
  ...SUNKEN_BAY,
  ...SLEDGE,
  ...BREACH,
  ...GATE_HOUSE,
  ...VAULTS,
  ...STEPS_DOWN,
  ...CAMP_DRESS,
  ...STAGE_DRESS,
];
