import { gridOf } from './27-banteay-chhmar-grid.js';

const { at } = gridOf(8);

const SHOULDER = [
  [at(5), 'he-face', -58],
  [at(9) + 8, 'he-fern'],
];

const HALL = [
  [at(20) + 8, 'he-root-nest', 'behind'],
  [at(21), 'he-curtain-thin-48', 'hang'],
  [at(24), 'he-pillar', 'behind'],
  [at(25), 'he-candles'],
  [at(27) + 4, 'he-mushrooms'],
];

const FIG = [
  [at(34), 'he-niche-1', 'behind'],
  [at(32) + 2, 'he-candles-b'],
  [at(41) + 8, 'he-niche-2', 'behind'],
  [at(39) + 12, 'he-candles-b'],
  [at(30), 'he-fern-dark'],
];

const TERRACES = [
  [at(45), 'he-spring', -54],
  [at(46), 'he-lotus', 'behind'],
  [at(48) + 8, 'he-pillar-low', 'behind'],
  [at(49) + 8, 'he-fern'],
];

const SHORE = [
  [at(53) + 8, 'he-lintel', -50],
  [at(54) + 8, 'he-doorway-propped', 'behind'],
  [at(59) + 8, 'he-niche-3', 'behind'],
  [at(57) + 8, 'he-candles'],
  [at(61), 'he-fern-dark'],
];

const BASIN = [
  [at(66), 'he-fern-bed', 'behind'],
  [at(71) + 8, 'he-pillar-stump', 'behind'],
];

// the ruined end of the last terrace: the next zone's half of the road shows the other half of it
const LAST_STONES = [[1452 - 142.5, 'sa-ruin']];

// `[offset, piece, where]` each: every piece is one of data/backdrops/banteay-chhmar-dress-heart.js
export const HEART_DRESS = [
  ...SHOULDER,
  ...HALL,
  ...FIG,
  ...TERRACES,
  ...SHORE,
  ...BASIN,
  ...LAST_STONES,
];
