import { GALLERY_EAST_PIECES } from './preah-khan-gallery-east-pieces.js';
import { GALLERY_LIFE } from './preah-khan-gallery-life.js';
import { GALLERY_WEST_PIECES } from './preah-khan-gallery-west-pieces.js';

// what lies on the water rocks with it, in four beats
const rocks = (name, period) => {
  const frames = [0, 1, 2, 3].map((beat) => `gallery/${name}-${beat}`);

  return [name, { file: frames[0], frames, period }];
};

const ON_WATER = Object.fromEntries([
  // the gold of the split, of the evening under the great arch, and of the lamps
  rocks('gleam-split', 14),
  rocks('gleam-arch', 17),
  rocks('gleam-drain', 11),
  rocks('gleam-oil', 11),
  rocks('gleam-cups', 13),
  rocks('gleam-step-a', 12),
  rocks('gleam-step-b', 15),
  // the two halls, upside down
  rocks('gleam-west', 19),
  rocks('gleam-east', 23),
  // the hoist's stone once it lies in the bay
  rocks('crane-lintel-shown', 21),
]);

const still = (names) =>
  Object.fromEntries(names.map((name) => [name, { file: `gallery/${name}` }]));

// The Split Tower and what stands round it (`pk_hall_painted.py`)
const SPLIT_TOWER = still([
  ...['split-cell', 'split-west', 'split-east', 'split-seat'],
  ...['low-wall-west', 'low-wall-east', 'low-window'],
  ...['pillar-tall-west', 'pillar-tall-east', 'pillar-short-west', 'pillar-short-east'],
  ...['low-heap', 'low-kerb-west', 'low-kerb-east', 'court-first-step'],
]);

export const GALLERY_DRESS = {
  ...GALLERY_WEST_PIECES,
  ...SPLIT_TOWER,
  ...GALLERY_EAST_PIECES,
  ...ON_WATER,
  ...GALLERY_LIFE,
};

// `walk` is the picture's row the feet stand on
export const GALLERY_DECKS = {
  pkRoof80: { file: 'gallery/low-roof-west', walk: 1 },
  pkRoof64: { file: 'gallery/low-roof-east', walk: 1 },
};
