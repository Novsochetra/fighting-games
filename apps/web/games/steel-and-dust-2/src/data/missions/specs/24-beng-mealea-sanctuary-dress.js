const straw = (kind) => `heap-kit-straw-${kind}`;

// the slabs of the court and of the gate over the drowned gallery, over all of the kit's
// (bm_scene_sanctuary_face.py). It hangs from the floor under its own middle
const FACE = [244, 'heap-court-face', -46];

// the block the hoist's rope runs over and the shaft it came up
const HOIST = [
  [72, 'heap-tackle', 'behind', 35],
  [56, 'heap-hoist-mouth', -176],
];

// the sanctuary's own spout, that still runs into the gallery
const SPOUT = [362, 'heap-spout', -15];

// a root of the fig that found the water there. It goes on from the one over the gable, so the line one
// walks on runs under it
const ROOT = [305, 'heap-fig-root', -58];

// the altar, with fresh marigolds that none of the raiders brought. The court's floor and its ledges are
// left clear for the fight
const OFFERED = [
  [201, 'heap-altar', 'behind', -1],
  [201, 'heap-marigolds', 'behind', 24],
];

// the upper edges of the stones he walks on, level by level (bm_scene_sanctuary_walk.py)
const WALKS = [
  [4, 'heap-walk-rim'],
  [112, 'heap-walk-step-left'],
  [192, 'heap-walk-court'],
  [272, 'heap-walk-step-right'],
  [332, 'heap-walk-gate'],
];

// what grows on the court, at its two ends: between them its line is bare
const FLOOR = [[108, straw(1)]];

// a few leaves off the two crowns, and petals dropped on the way from the altar up to the gate
const FALLEN = [
  [122, 'heap-leaf-1'],
  [168, 'heap-leaf-0'],
  [30, 'heap-leaf-2'],
  [88, 'heap-leaf-0'],
  [209, 'heap-petal-0'],
  [222, 'heap-petal-1'],
  [257, 'heap-petal-0'],
  [273, 'heap-petal-1'],
  [288, 'heap-petal-0'],
];

// who lives here and minds neither the lamps nor her
const AT_HOME = [
  [312, 'heap-frog', -52],
  [283, 'heap-bat', 'sky', -56],
];

export const SANCTUARY_DRESS = [
  ...HOIST,
  FACE,
  SPOUT,
  ...WALKS,
  ROOT,
  ...OFFERED,
  ...FLOOR,
  ...FALLEN,
  ...AT_HOME,
];
