// the court of the eight-sided tower: the shell's landing, the enclosure wall on its two piers with
// candles in its bay and the raiders' trestle on it, the shelf of the tower's candles over the old
// drain where a lamp burns, then the palisade, the marsh and the north gate
const LANDING = [
  [772, 'mo-nest-tree', 'behind'],
  [772, 'mo-grip-nests', -23],
  [762, 'mo-grass-sway'],
  [790, 'mo-grass'],
  [792, 'wall-fern-b', -4],
  [788, 'mo-hare'],
];

// the ground's face under the court, an old drain still running in it
const FACE = [
  [850, 'mo-face-court', -56],
  [855, 'mo-spout', -56],
];

const ENCLOSURE = [
  [844, 'mo-bay', 'behind'],
  [806, 'mo-pier-west'],
  [882, 'mo-pier-east'],
  [802, 'mo-lip', 28],
  [796, 'mo-creeper', 14],
  [844, 'mo-niche', 20],
  [822, 'mo-pots'],
  [846, 'mo-candle-row'],
  [866, 'mo-oil-lamp'],
  [876, 'mo-heap', 'top'],
  [822, 'mo-grass-sway', 'top'],
  [896, 'mo-creeper', 16],
];

const TOWER_FOOT = [
  [956, 'mo-drain', 'behind', -50],
  [956, 'mo-oil-lamp', -48],
  [932, 'fall-24', -40],
  [946, 'wall-root-a', -30],
  [982, 'mo-creeper', -48],
  [950, 'wall-moss-b', -2],
  [938, 'mo-candle-row'],
  [956, 'mo-incense'],
  [974, 'torch'],
  [996, 'mo-grass-sway'],
  [996, 'wall-root-c', -10],
  [960, 'butterfly-pale', 30],
];

const MARSH = [
  [1052, 'mo-walk-shade', 'behind', 6],
  [1120, 'north-gate', 'behind'],
  [1120, 'mo-gate-door', 'behind'],
  [1078, 'mo-reeds-sway'],
  [1022, 'mo-reeds'],
  [1074, 'frog'],
  [1086, 'mo-rope-post'],
  [1100, 'mo-grass-sway'],
  [1014, 'fall-24', -4],
  [1090, 'mo-fern', -6],
  // where the far water would show as a square between the boards and the bank
  [1068, 'mo-fern', 'behind', 7],
  [1064, 'mo-fern', 'behind', 21],
  [1097, 'mo-fern', 'behind'],
  // two of the treads' ends unlike the rest
  [1122, 'mo-tread-chips', -18],
  [1135, 'mo-tread-moss', -20],
  [1140, 'wall-root-d', -60],
  [1148, 'fall-48', -46],
];

const LIPS = [
  [902, 'mo-grass'],
  [912, 'wall-fern-a', -4],
];

// the road out, over a fallen stretch of the enclosure: the great tree the scene changes behind
const WAY_OUT = [
  [1226, 'mo-exit-tree', 'behind'],
  [1226, 'mo-exit-crown', 80],
  [1224, 'mo-exit-roots'],
  [1194, 'dove', 66],
  [1168, 'mo-grass-sway'],
  [1258, 'mo-laterite'],
  [1262, 'butterfly-pale', 34],
];

export const MOAT_COURT = [
  ...LANDING,
  ...FACE,
  ...ENCLOSURE,
  ...TOWER_FOOT,
  ...MARSH,
  ...LIPS,
  ...WAY_OUT,
];
