import { floodArt } from './flood-art.js';

const picture = (name, width, height) => ({
  ready: true,
  image: { name, width, height },
  turned: { name: `${name} turned`, width, height },
});

const loop = (name, width, height, count) =>
  Array.from({ length: count }, () => picture(name, width, height));

export const clearArt = () => ({
  clear: true,
  drowned: {},
  mirrors: new Map(),
  mirrored: null,
  createCanvas: floodArt().createCanvas,
  flood: loop('flood', 384, 104, 4),
  'flood-back': loop('back', 384, 26, 4),
  'flood-near': loop('near', 512, 40, 4),
  'flood-lap': loop('lap', 14, 6, 4),
  'flood-mirror': loop('mask', 512, 15, 1),
  'flood-wet': loop('wet', 512, 10, 1),
  glints: loop('glints', 512, 24, 4),
  'glints-pale': loop('pale glints', 512, 24, 4),
  ring: loop('ring', 42, 7, 4),
  'splash-l': loop('splash-l', 62, 38, 5),
  'splash-s': loop('splash-s', 22, 12, 5),
  wade: loop('wade', 44, 9, 4),
  wake: loop('wake', 56, 12, 4),
  'clear-depth': loop('depth', 512, 104, 1),
  'clear-shore': loop('shore', 512, 104, 1),
  'clear-line': loop('line', 512, 16, 4),
  'clear-meets': loop('dark line', 512, 16, 4),
  'lake-floor': loop('floor', 512, 51, 1),
  'lake-floor-light': loop('floor light', 512, 51, 8),
  'shoal-fish': loop('fish', 13, 5, 12),
  caustics: loop('light', 256, 64, 8),
  'caustics-bed': loop('bed light', 256, 6, 8),
  weir: loop('stream', 8, 32, 1),
  'weir-lip': loop('lip', 16, 12, 4),
  'weir-foam': loop('foam', 36, 12, 4),
  'pools-clear-depth': loop('pool depth', 512, 104, 1),
  'pools-clear-shore': loop('pool shore', 512, 104, 1),
});
