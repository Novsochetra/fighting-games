// what gives a Koh Ker raider hiding behind a cover away (`hideIn`'s tell): the tuft of his leaf
// cape over the cover's top, twitching every two seconds, two glints beside it once a hero is
// within 120, and the leaves he bursts out of the cover with
export const LEAF_TELL = {
  sprite: 'tell-tuft',
  twitch: 10,
  period: 120,
  glintRange: 120,
  burst: 'leaves',
  flush: 'tell-flush',
  flushTicks: 8,
  drops: true,
};

// the covers of Koh Ker at the size of their pictures, and where the tuft sits on each one's top
export const COVERS = {
  cart: ['cover-cart', { width: 47, height: 46, tuft: [8, 6] }],
  shrine: ['cover-shrine', { width: 38, height: 44, tuft: [2, 2] }],
  mound: ['cover-mound', { width: 40, height: 56 }],
  bricks: ['cover-bricks', { width: 41, height: 36 }],
  lintel: ['cover-lintel', { width: 41, height: 40, tuft: [-12, 2] }],
  blocks: ['cover-blocks', { width: 33, height: 50, tuft: [0, 2] }],
  blocksB: ['cover-blocks-b', { width: 33, height: 44 }],
  stack: ['cover-stack', { width: 53, height: 40, tuft: [0, 4] }],
  crate: ['cover-crate', { width: 42, height: 46, tuft: [0, 2] }],
  windbreak: ['cover-windbreak', { width: 39, height: 56, tuft: [0, 2] }],
};

export const cover = (at, name) => [at, ...COVERS[name]];
