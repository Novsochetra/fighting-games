import { hideIn } from '../ambushes.js';

// a dove at rest on the cover takes off as the raider behind it gathers himself
export const DOVE_TELL = {
  sprite: 'dove-tell',
  period: 120,
  twitch: 8,
  glintRange: 120,
  burst: 'leaves',
  flush: 'dove-flight',
  flushTicks: 6,
  flushRise: 0.6,
  flees: true,
};

// under the ground, where no dove would sit, a moon moth
export const MOTH_TELL = {
  ...DOVE_TELL,
  sprite: 'moth-tell',
  burst: 'grit',
  flush: 'moth-flight',
  flushTicks: 4,
  flushRise: 0.9,
};

// how wide each stands solid and how high the dove sits on it; each shakes once as its raider gets
// ready, and he comes up from behind it
const solid = (width, height, more = {}) => ({ width, height, stir: true, ...more });

export const COVERS = {
  // the dove's feet are on its bricks, left of the shaft, its tail before them
  cart: ['hide-cart', solid(75, 43, { tuft: [-14, 5] })],
  mound: ['hide-mound', solid(38, 45, { tuft: [1, 3] })],
  bricks: ['hide-bricks', solid(45, 41)],
  doorframe: ['hide-doorframe', solid(60, 37)],
  // before the lookout's legs, the dove on the end of its deck, as no bird fits between deck and hull
  canoe: ['hide-canoe', solid(58, 36, { front: true, tuft: [-12, -12] })],
  // on the coping over it, clear of the shovel's handle
  laterite: ['hide-laterite', solid(33, 41, { tuft: [-6, -7] })],
  sorting: ['hide-sorting', solid(42, 45)],
  boulders: ['hide-boulders', solid(48, 41)],
  sledge: ['hide-sledge', solid(48, 44, { tuft: [-6, 0] })],
  rootmass: ['hide-rootmass', solid(64, 39)],
  pinnacle: ['hide-pinnacle', solid(44, 42, { tuft: [-6, 0] })],
  spoil: ['hide-spoil', solid(46, 38)],
  // the Dig's own two have the moth, flat on the upper basket's side and on the topmost lintel's end
  baskets: ['hide-baskets', solid(52, 41, { tuft: [3, 12] })],
  lintels: ['hide-lintels', solid(32, 43, { tuft: [5, 9] })],
  barrel: ['hide-barrel', solid(36, 38)],
};

// `where` 'top' stands it on the highest deck there
export const cover = (at, name, where) => {
  const [piece, size] = COVERS[name];

  return [at, piece, where === undefined ? size : { ...size, where }];
};

export const hide = (kinds, at, tell = DOVE_TELL) => hideIn(kinds, { cover: at, tell });
