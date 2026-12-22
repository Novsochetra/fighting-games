// he lands on what came down with him, in the day through the hole: earth, brick and the roots it tore
const LANDING = [
  [46, 'dig-heap'],
  // the mattocks they had been digging it out with
  [101, 'di-hoes'],
  [114, 'dig-spill-down', -8],
  [112, 'hang-creep', 'hang'],
  [130, 'di-soil'],
  [70, 'butterfly-pale', 58],
];

// the raiders' tools by the props they set under the sagging footing, a lamp behind their cover
const PROPS = [
  [176, 'dig-drain', -30],
  [236, 'dig-crack', -44],
  [124, 'gecko', 84],
  [146, 'dig-crack', 78],
  [193, 'lantern', 'hang'],
  [160, 'dig-lamp-foot'],
  [161, 'oil-lamp', 8],
  [188, 'dig-rat'],
  [230, 'hang-fig', 'hang'],
  [240, 'wall-root-d', 76],
  [251, 'hang-root', 'hang'],
  [262, 'frog'],
];

// the seep pool under the second hole, roots dripping into it and a stone they dropped in it
const POOL = [
  [358, 'hang-fig', 'hang'],
  [380, 'lantern', 'hang'],
  [318, 'dragonfly', 22],
  // a niche in the broken arch over it, its leaf stone left and no lamp in it
  [424, 'dig-niche', 114],
];

// the low drift under the store, its floor on piers of the old footing, lit by one lamp on a table
const DRIFT = [
  [400, 'dig-shore'],
  [440, 'dig-ledge', 28],
  [440, 'candle', 37],
  [464, 'dig-pier'],
  [560, 'dig-pier'],
  [416, 'di-baskets'],
  [506, 'di-table'],
  [500, 'oil-lamp', 17],
  [548, 'rd-sacks'],
  [607, 'dig-spill-up', -8],
];

// the looted lintels and carvings in the store, by torchlight: one propped on two stacks, the rest
// stood where they were dropped
const STORE = [
  [400, 'torch', 'top'],
  [458, 'dig-lintel', 'top'],
  [520, 'oil-lamp', 'top'],
  [556, 'rd-sacks', 'top'],
  [586, 'dig-pediment', 'top'],
  [604, 'lantern-post', 'top'],
];

// the old footing, its ledge out over the raiders' fire, and on the ledge's end the torch that lights the
// hoist's fight, clear of all that stands on its floor
const FOOTING = [
  [630, 'dig-shore-b'],
  // over the lump that is about to go: the facing is off, its core brick bare
  [660, 'dig-core', 86],
  [652, 'gecko-wary', 44],
  [676, 'wall-root-c', -12],
  [866, 'dig-crack-low', -20],
  [658, 'dig-course', -12],
  [704, 'brazier'],
  [702, 'dig-embers', 'top'],
  [702, 'rd-tripod', 'top'],
  [760, 'dig-drain-b', -36],
  [756, 'torch', 'top'],
];

// the hoist's bay: its drum and the bricks waiting to go up
const HOIST = [
  [806, 'dig-pyramid'],
  [934, 'rope-drum'],
  [928, 'lantern', 'hang'],
  [908, 'oil-lamp'],
  // the bay's floor ends at the zone's own: its broken end stands on this
  [957, 'dig-pier', -36],
];

export const DIG_DRESS = [...LANDING, ...PROPS, ...POOL, ...DRIFT, ...STORE, ...FOOTING, ...HOIST];
