import { EAVE } from './24-beng-mealea-roofs-ground.js';

// where the painting of the whole road begins: at the gallery the field ends with, whose roof is that high there
const ROAD_FROM = -188;

// what a gallery hides is on its floor (no third part); what lies on its roof is there `top`, and roots hang
// from under it
const FIRST_ROOF = [
  [-120, 'roofs-grass-0'],
  [-22, 'roofs-buds'],
  [96, 'roofs-coil'],
  [116, 'roofs-grass-3'],
  [170, 'roofs-moss-0'],
];

const FIRST_BAY = [
  [200, 'roofs-leaves'],
  [264, 'roofs-fern-0'],
];

const SECOND_ROOF = [
  [300, 'roofs-grass-2', 'top'],
  [504, 'roofs-grass-1', 'top'],
  [336, 'roofs-rubble-1'],
];

// somebody has lit a candle in the niche of the side roof's hall
const SIDE_ROOF = [
  [566, 'roofs-candle', 9],
  [548, 'roofs-moss-1', 'top'],
  [590, 'roofs-bud-0', 'top'],
];

const SECOND_BAY = [
  [618, 'roofs-fern-1'],
  [662, 'roofs-rubble-1'],
];

const CAMP = [
  [700, 'roofs-grass-0', 'top'],
  [806, 'roofs-pot', 'top'],
  [772, 'roofs-coil', 'top'],
  [836, 'roofs-jar', 'top'],
  [872, 'roofs-moss-2', 'top'],
];

const UNDER_CAMP = [
  [708, 'roofs-rubble-0'],
  [792, 'roofs-candle'],
];

// the lamp that lights by itself, before the ridge that gives way: nothing stands on that (columns 63 to
// 68), or it would hang in the air as it goes
const SAG = [
  [924, 'roofs-grass-3'],
  [984, 'roofs-lamp'],
  [1122, 'roofs-bud-fallen'],
  [1142, 'roofs-grass-1'],
];

const HOME = [
  [60, 'squirrel'],
  [728, 'dove-off', 'top', -2],
];

export const ROOFS_DRESS = [
  // the stones of the whole road and the temple on them, before all that stands there
  [ROAD_FROM, 'roofs-road', -EAVE],
  ...FIRST_ROOF,
  ...FIRST_BAY,
  ...SECOND_ROOF,
  ...SIDE_ROOF,
  ...SECOND_BAY,
  ...CAMP,
  ...UNDER_CAMP,
  ...SAG,
  ...HOME,
];
