// each piece's left edge from the zone's left wall, 128 further on than its design in Pixelize has it
// (scene 12), and its foot over the ground under that edge

// the old well the lift comes up, its rim seen over it, and the raiders' gantry
const WELL_HEAD = [
  [22, 'plat-curb', 'behind', -2],
  [70, 'plat-curb-low', 'behind', -2],
  [6, 'plat-gantry', 'behind', -2],
  [-16, 'plat-well', 'ground', -40],
];

const BACK = [
  [464, 'plat-mast-low', 'behind', -2],
  // the crown of what lies buried in the dig
  [519, 'plat-crown', 'behind', -8],
  [738, 'plat-mast', 'behind', -2],
];

const NEAR = [
  [114, 'plat-heap', 'ground', -3],
  [254, 'plat-basin', 'ground', -2],
  [306, 'plat-dish', 'ground', -2],
  [390, 'plat-keeper-monkey', 'ground', -2],
  [664, 'plat-torn-slabs', 'ground', -2],
  [700, 'plat-keeper-eagle', 'ground', -2],
];

const GREEN = [
  [168, 'plat-cotton-a', 'ground', -2],
  [220, 'plat-cotton-b', 'ground', -2],
  [202, 'plat-straw-low', 'ground', -2],
  [372, 'plat-straw-high', 'ground', -2],
  [732, 'plat-straw-middle', 'ground', -2],
];

export const PLATFORM_DRESS = [...WELL_HEAD, ...BACK, ...NEAR, ...GREEN];
