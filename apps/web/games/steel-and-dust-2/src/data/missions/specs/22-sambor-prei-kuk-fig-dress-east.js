import { colsFrom } from './22-sambor-prei-kuk-kit.js';

const col = colsFrom(4);

// the diggers' camp on the far bank: a sledge of brick they mean to take, a fire, and their stage
// against the stump of a tower they are stripping
const CAMP = [
  [col(45.4), 'fi-tower-stump', 'behind'],
  [col(45), 'sledge-load'],
  [col(52.5), 'fi-fern'],
  [col(55), 'brazier'],
  [col(42.5), 'torch'],
  [col(51.75), 'hornbill-sit', 31],
  [col(48.2), 'butterfly', 36],
  [col(46.8), 'fi-tools', 'top'],
];

// under the camp, the vaults they store what they dig in; the floor is 64 under the walk
const CAMP_VAULTS = [
  [col(47.5), 'fi-pier', -64],
  [col(44.2), 'di-lintels', -64],
  [col(45.9), 'fi-gourds', -64],
  [col(49.8), 'fi-baskets', -64],
  [col(52.2), 'di-bricks', -64],
  [col(50.4), 'lantern', -53],
  [col(45.15), 'candle', -64],
  [col(48.9), 'wall-root-b', -56],
  [col(51.3), 'wall-crack-a', -54],
  [col(43.6), 'wall-root-c', -42],
  [col(52.4), 'wall-root-a', -46],
  [col(47.5), 'gecko', -52],
];

// the last of the enclosure: its wall cracked, the floor in front of it about to go
const ENCLOSURE = [
  [col(57.4), 'wall-crack-b', 40],
  [col(60.2), 'wall-crack-a', 34],
  [col(63.4), 'wall-moss-b', 49],
  [col(65.8), 'wall-root-d', 8],
  [col(59), 'wall-fern-a', 50],
  [col(62.2), 'fi-root-niche', 0],
  [col(63.1), 'fi-seedling', 66],
  [col(60.4), 'wall-moss-a', 51],
  [col(57.8), 'stone-frame'],
  [col(57.9), 'wheel-spoked'],
  [col(66.6), 'rd-wood'],
  [col(64.6), 'fi-finial', 'top'],
  [col(66.4), 'fi-fern', 'top'],
  [col(67.2), 'squirrel', 'top'],
  [col(64.4), 'fall-fig-24', 14],
  [col(69.9), 'fi-facing', -70],
  [col(68.6), 'fall-fig-48', -48],
  [col(69.4), 'wall-root-d', -40],
  [col(70.5), 'fi-sapling-heap'],
];

// the cellar under that floor, with what fell into it long ago, and the roots of the fig let down into it;
// the hole that opens there shows the same heaps (fall-hole)
const HOLE = [
  [col(62.5), 'fi-cellar', 'behind', -56],
  [col(59.5), 'hang-root', 'hang'],
  [col(65.2), 'hang-root', 'hang'],
];

export const FIG_DRESS_EAST = [...CAMP, ...CAMP_VAULTS, ...ENCLOSURE, ...HOLE];
