// `[offset, piece, where]` each: every piece is one of data/backdrops/banteay-chhmar-dress-yard.js

// the sun's own screen, kept low and quiet
const SIFTING = [
  [92, 'yd-coil'],
  [130, 'yd-lamp-post'],
  [147, 'yd-dog'],
  [208, 'yd-skin-a', -13],
  [384, 'yd-hat'],
  [343, 'yd-mallet'],
  // it is ten in the morning, and the hens have gone to roost
  [180, 'yd-hen', 'top'],
  [192, 'yd-hen', 'top'],
];

const CELLAR = [
  [174, 'yd-wedges', -48],
  [204, 'yd-water-jar', -48],
  [231, 'yd-lantern-set', -48],
];

const LANES = [
  [528, 'yd-crane'],
  [428, 'yd-wedges'],
  [460, 'yd-lantern-short', 12],
  [494, 'yd-spill-b'],
  [541, 'yd-lantern-set'],
  [600, 'yd-chips'],
  [468, 'yd-sleeper', -36],
  [612, 'yd-duckboard'],
];

const WHEEL = [
  [678, 'yd-wheel'],
  [727, 'yd-block-b'],
  [727, 'yd-fall', 17],
];

const GANTRY = [
  [852, 'yd-gantry'],
  [740, 'yd-lantern-short', 58],
  [964, 'yd-lantern-short', 50],
  [890, 'yd-hook', 26],
  [812, 'yd-skin-b', -13],
  [858, 'yd-duckboard'],
  [884, 'yd-saw-horse'],
];

const BEARERS = [
  [806, 'yd-rollers', -56],
  [846, 'yd-coals', -56],
  [882, 'yd-coil', -56],
];

const HEAP = [
  [1010, 'yd-heap-tall'],
  [1036, 'yd-lamp-post-b'],
  [1108, 'yd-heap-leaf'],
];

export const YARD_DRESS = [
  ...SIFTING,
  ...CELLAR,
  ...LANES,
  ...WHEEL,
  ...GANTRY,
  ...BEARERS,
  ...HEAP,
];
