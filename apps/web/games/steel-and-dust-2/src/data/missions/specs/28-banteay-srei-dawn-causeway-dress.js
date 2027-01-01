// each piece's left edge from the zone's left wall, where its design in Pixelize has it (scene 8),
// and its foot over the ground under that edge

const BACK = [
  [555, 'way-under-wall', 'behind', -2],
  [555, 'way-piers', 'behind', -2],
  [830, 'way-gate', 'behind', -1],
  [92, 'way-gallery-first', 'behind', -2],
  [224, 'way-gallery-stump', 'behind', -1],
  [262, 'way-gallery-long', 'behind', 22],
];

const POSTS = [
  [-150, 'way-post-cracked', 'behind', -1],
  [-130, 'way-post-whole', 'behind', -1],
  [-102, 'way-post-leaning', 'behind', -1],
  [44, 'way-post-cloth', 'behind', -1],
  [806, 'way-post-sunk', 'behind', 15],
  [1004, 'way-post-whole', 'behind', -9],
  [1016, 'way-post-headless', 'behind', -1],
];

const NEAR = [
  [-86, 'way-sledge', 'ground', -4],
  [124, 'way-jar', 'ground', -1],
  [174, 'way-heap', 'ground', -1],
  [330, 'way-store', 'ground', -1],
  [424, 'way-fire', 'ground', -1],
  [842, 'way-lamp', 'ground', -1],
  [970, 'way-lamp', 'ground', -1],
];

const STRAW = [
  [24, 'way-straw-middle', 'ground', -1],
  [260, 'way-straw-low', 'ground', 23],
  [712, 'way-straw-middle', 'ground', 71],
  [766, 'way-straw-high', 'ground', -1],
  [818, 'way-straw-low', 'ground', 7],
  [1000, 'way-straw-middle', 'ground', -17],
];

export const CAUSEWAY_DRESS = [...BACK, ...POSTS, ...NEAR, ...STRAW];
