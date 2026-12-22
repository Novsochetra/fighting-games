import { BENDING, IN_WALL, PUDDLES, STANDING, TRAILING } from './phnom-da-dress-hill-pieces.js';

const file = (name, frame) => `dress/${name}-${frame}`;

const playing = (name, beats, look) => ({
  file: file(name, 0),
  frames: beats.map((beat) => file(name, beat)),
  ...look,
});

const every = (names, look) => Object.fromEntries(names.map((name) => [name, look(name)]));

const THERE_AND_BACK = [0, 0, 1, 2, 2, 1];
const FLICKER = [0, 1, 2, 3];

// `lit` marks the flames in each picture, where the scene's halo and pool of light go
const burning = (name, sink, lit) => playing(name, FLICKER, { period: 6, sink, lit });

const FIRES = {
  'cave-torch': burning('cave-torch', 2, [[5, 9]]),
  'cave-candle': burning('cave-candle', 2, [[4, 2]]),
  'terrace-lamp': burning('terrace-lamp', 2, [[11, 3]]),
  'raid-pot': burning('raid-pot', 2, [[19, 20]]),
};

export const PHNOM_DA_HILL_DRESS = {
  ...every(STANDING, () => ({ sink: 2 })),
  ...every(IN_WALL, () => ({})),
  ...every(BENDING, (name) => playing(name, THERE_AND_BACK, { period: 13, sink: 2 })),
  ...every(TRAILING, (name) => playing(name, THERE_AND_BACK, { period: 17 })),
  ...every(PUDDLES, (name) => playing(name, THERE_AND_BACK, { period: 15, sink: 3 })),
  ...FIRES,
};

// `walk` is the deck's surface row in its picture; a log gives a row underfoot
export const PHNOM_DA_HILL_DECKS = {
  pdTrunk96: { file: 'decks/pdTrunk96', walk: 19, sink: 1 },
  pdTrestle32: { file: 'decks/pdTrestle32', walk: 0, sink: 0 },
};
