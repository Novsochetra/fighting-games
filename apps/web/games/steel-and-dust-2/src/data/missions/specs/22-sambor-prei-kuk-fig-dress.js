import { FIG_DRESS_EAST } from './22-sambor-prei-kuk-fig-dress-east.js';
import { colsFrom } from './22-sambor-prei-kuk-kit.js';

const col = colsFrom(4);

// the road up from the ravine's scaffold: the fig's first roots down the brick, a pile of what fell;
// where the ravine's rock meets the ruin's brick, roots and a heap of brick hold both
const ROAD = [
  // the far half of the tree the ravine ends behind
  [-148, 'ra-exit-fig', 'behind'],
  [-156, 'wall-root-d', -104],
  [-148, 'fi-grip-a'],
  [-146, 'wall-root-d', -58],
  [-140, 'fall-fig-48', -48],
  [-128, 'fi-fern'],
  [-100, 'fi-heave-a'],
  [-92, 'wall-root-b', -40],
  [-78, 'fi-blind-arch', -96],
  [-46, 'fi-figs'],
  [-28, 'fi-seedling'],
  [-26, 'wall-crack-b', -50],
  [-84, 'butterfly', 30],
  [-114, 'snake'],
];

// the paving at the top of the ravine's scaffold, heaved by the roots of a fig long gone
const PAVING = [
  [col(0.6), 'lantern-post'],
  [col(2.4), 'fi-stump'],
  [col(1.4), 'fi-lotus-brick'],
  [col(3.6), 'fi-candles'],
  [col(4.7), 'fi-heave-a'],
  [col(5.6), 'fi-seedling'],
  [col(2.2), 'wall-niche-fig', -46],
  [col(0.4), 'wall-crack-b', -58],
  [col(4.3), 'wall-drain', -68],
  [col(3.6), 'wall-crack-d', -84],
  [col(0.9), 'wall-fern-b', -76],
  [col(5.2), 'fi-grip-a'],
  [col(2.05), 'bee-eater', 22],
];

// the undercroft: the raiders' stash in the dark, two candles of whoever still comes to pray
const UNDERCROFT = [
  [col(8.3), 'fi-recess', 14],
  [col(16.6), 'fi-shelf', 12],
  [col(9.5), 'fi-pier'],
  [col(15.5), 'fi-pier'],
  [col(6.9), 'rd-tools'],
  [col(11.75), 'cv-beads'],
  [col(12.5), 'fi-sapling-heap'],
  [col(8.4), 'fi-candles'],
  [col(17.4), 'oil-lamp'],
  [col(6.6), 'hang-root', 'hang'],
  [col(13.5), 'hang-root', 'hang'],
  [col(9.5), 'gecko', 6],
];

// the undercroft's broken roof: the fig's roots over it, one arch of them heaving a slab of the
// floor above up off it
const ROOF = [
  [col(14.5), 'root-arch-b', 'behind', 80],
  [col(15.8), 'fi-seedling', 80],
  [col(22), 'squirrel-run', 'top'],
  [col(19.8), 'ants', 'top'],
  [col(6.8), 'fi-finial', 'top'],
  [col(9.6), 'fi-heave-b', 'top'],
  [col(10.5), 'fi-fern', 'top'],
  [col(7.6), 'fi-grip-a', 'top'],
  [col(14.9), 'fi-fig-heap', 'top'],
  [col(16.6), 'fi-grip-b', 'top'],
  [col(17.4), 'fi-leaves', 'top'],
];

// the rubble pit under the great root: what fell into it, lit by the day through the canopy
const PIT = [
  [col(23) + 15, 'fi-step', -52],
  [col(18.6), 'fi-fern'],
  [col(21.5), 'fi-pediment'],
  [col(19.7), 'fi-bricks'],
  [col(19.8), 'fi-seedling'],
  [col(20.8), 'butterfly-pale', 28],
];

// the plinth of the fig tower: its offerings, its lump of brick held up on a root
const PLINTH = [
  [col(27), 'fi-ledge-prop', 'behind', -4],
  [col(28.1), 'fi-fig-few', 'top'],
  [col(25.6), 'fi-nest-fork', 'top'],
  [col(27), 'fi-ledge-grip', 'top'],
  [col(29.4), 'of-candles'],
  [col(32.6), 'fi-heave-b'],
  [col(33.4), 'fi-leaves'],
  [col(26.2), 'squirrel'],
  [col(32.9), 'dove'],
];

// two vaults under the plinth on a pier between them, the seep of the split come through to them
const PLINTH_VAULT = [
  [col(28.5), 'fi-pier', -64],
  [col(26.6), 'wall-root-d', -42],
  [col(32.2), 'wall-root-b', -40],
  [col(30.6), 'fi-slit', -46],
  [col(29.8), 'wall-fern-c', -36],
  [col(32.3), 'fi-lotus-brick', -64],
  [col(26.2), 'fi-dragonfly', -44],
];

// the split: roots down every face into the seep, a shelf of fallen brick past it, a candle somebody
// left in the rock, and the fig's air roots let down from the boughs over it
const SPLIT = [
  [col(39.4), 'hang-creep', 'sky'],
  [col(41.2), 'hang-root', 'sky'],
  [col(35.2), 'fall-fig-48', -48],
  [col(34.8), 'fall-fig-24', -30],
  [col(35.7), 'fall-fig-32', -34],
  [col(41.3), 'fall-fig-24', -28],
  [col(37.8), 'fi-niche-broken', 26],
  [col(36.6), 'wall-fern-b', 26],
  [col(39.4), 'wall-root-b', 8],
  [col(36.9), 'mo-reeds'],
  [col(39.2), 'te-rubble'],
  [col(35), 'frog', -27],
  [col(36.4), 'fi-dragonfly', 22],
  [col(40.5), 'fi-fern'],
  [col(41.5), 'fi-leaves'],
];

export const FIG_DRESS = [
  ...ROAD,
  ...PAVING,
  ...UNDERCROFT,
  ...ROOF,
  ...PIT,
  ...PLINTH,
  ...PLINTH_VAULT,
  ...SPLIT,
  ...FIG_DRESS_EAST,
];
