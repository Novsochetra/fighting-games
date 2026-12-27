const still = (names) =>
  Object.fromEntries(names.map((name) => [name, { file: `gallery/${name}` }]));

// laid by their left edges, as they end on the column where the floor does
const byTheirLeft = (names) =>
  Object.fromEntries(names.map((name) => [name, { file: `gallery/${name}`, anchor: 'left' }]));

// what `23-preah-khan-gallery-west.js` lays, its jars and the plug of its roof
export const GALLERY_WEST_PIECES = {
  ...still(['landing-wall', 'landing-arch', 'pillar-hall-west', 'pillar-hall-east']),
  ...byTheirLeft(['vault', 'jamb', 'landing-front', 'hall-front', 'fallen-slab']),
  'roof-plug': { file: 'gallery/roof-plug' },
  'hide-jars': { file: 'gallery/hide-jars', sink: 1 },
  // the tip of its flame a pixel aside, now to this side, now to that
  'drain-lamp': {
    file: 'gallery/drain-lamp-0',
    frames: [0, 1, 0, 2].map((i) => `gallery/drain-lamp-${i}`),
    period: 9,
  },
};
