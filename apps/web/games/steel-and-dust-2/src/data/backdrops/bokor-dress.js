import { SET_PIECES } from './bokor-dress-pieces.js';

const numbered = (name, count) => Array.from({ length: count }, (_, i) => `${name}-${i}`);

const DRESSING = [
  ...numbered('road', 11),
  ...numbered('heath', 11),
  ...numbered('terrace', 12),
  ...numbered('cellar', 9),
  ...numbered('roof', 13).filter((name) => name !== 'roof-7'),
];

const animated = (names, period) => ({
  file: `dress/${names[0]}`,
  frames: names.map((name) => `dress/${name}`),
  period,
});

const LIT = {
  'wall-lamp-lit': { lit: [[13, 14]] },
  'hurricane-lit': { lit: [[2, 7]] },
  'candles-lit': { lit: [[3, 4]] },
  'candles-lit-b': { lit: [[3, 4]] },
  'lamp-post-lit': { lit: [[9, 12]] },
  'lantern-crate': { lit: [[11, 6]] },
  'lantern-rack': {
    lit: [
      [20, 11],
      [8, 13],
    ],
  },
  'candle-rock': { lit: [[6, 4]] },
  'spirit-house': { lit: [[8, 20]] },
  'incense-lamps': {
    lit: [
      [0, 8],
      [11, 8],
    ],
  },
  'oil-lamps': { lit: [[7, 1]] },
  'roof-7': { lit: [[2, 7]] },
  chandelier: {
    lit: [
      [5, 28],
      [18, 27],
    ],
  },
};

const PLACED = {
  // hung below the Heath's first tiles from their left end, as only the cable car sees under them
  'heath-skirt-cliff': { anchor: 'left' },
  'heath-skirt-side': { anchor: 'left' },
  'station-head-rock': { anchor: 'left' },
  'lantern-swing': {
    ...animated(['lantern-0', 'lantern-1', 'lantern-2', 'lantern-1'], 22),
    lit: [[5, 16]],
  },
  'bell-swing': animated(['bell-0', 'bell-1'], 14),
  'crow-tell': animated(['crow-0', 'crow-1'], 6),
  'crow-flight': animated(['crow-2', 'crow-3', 'crow-2', 'crow-3'], 5),
  crow: { file: 'dress/crow-0' },
  frog: animated(['frog-0', 'frog-0', 'frog-0', 'frog-1'], 70),
  moths: animated(['moth-0', 'moth-1'], 4),
  owl: { file: 'dress/owl' },
  cat: { file: 'dress/cat' },
  rat: { file: 'dress/rat' },
  'rat-tell': animated(['rat', 'rat-turned'], 10),
  'rat-run': animated(['rat-turned', 'rat'], 4),
  'bats-hang': animated(['bat-hang-0', 'bat-hang-1'], 40),
  tuft: animated(['tuft-0', 'tuft-1'], 50),
  waterfall: animated(['waterfall-0', 'waterfall-1', 'waterfall-2', 'waterfall-3'], 8),
  'camp-fire': { ...animated(['fire-0', 'fire-1', 'fire-2', 'fire-3'], 6), lit: [[6, 6]] },
};

export const BOKOR_DRESS = {
  ...Object.fromEntries([...SET_PIECES, ...DRESSING].map((name) => [name, {}])),
  ...LIT,
  ...PLACED,
};

// a hung deck (a bridge, a catwalk, a grating) gives a little underfoot
const deck = (walk, sink = 0) => ({ walk, sink });

export const BOKOR_DECKS = Object.fromEntries(
  Object.entries({
    bkBrokenBridge: deck(1, 1),
    bkStoneBridge: deck(1),
    bkDeckPagoda: deck(0),
    bkDeckSlab: deck(0),
    bkBalcony32: deck(5),
    bkBalcony48: deck(18),
    bkBalcony64: deck(26),
    bkCatwalk48: deck(0, 1),
    bkCatwalk80: deck(0, 1),
    bkGrating: deck(0, 1),
    bkTankDeck: deck(18),
  }).map(([name, place]) => [name, { file: `decks/${name}`, ...place }]),
);
