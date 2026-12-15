import { COVERS, FLAT, SMALL } from './banteay-srei-dress-pieces.js';

const animated = (names, period) => ({
  file: `dress/${names[0]}`,
  frames: names.map((name) => `dress/${name}`),
  period,
});

const frames = (name, count) => Array.from({ length: count }, (_, i) => `${name}-${i}`);

// `lit` marks the flames in each picture, where the scene's halo breathes on them
const LIT = {
  'moat-7': {
    sink: 2,
    lit: [
      [5, 4],
      [12, 4],
      [19, 4],
    ],
  },
  'raid-3': { sink: 2, lit: [[13, 16]] },
  'offer-3': {
    sink: 2,
    lit: [
      [5, 1],
      [10, 1],
      [15, 3],
    ],
  },
  'terrace-7': { sink: 2, lit: [[10, 3]] },
  'lamp-shelf': {
    sink: 2,
    lit: [
      [8, 5],
      [15, 5],
      [22, 5],
    ],
  },
  niche: { lit: [[11, 12]] },
};

const PLACED = {
  torch: { ...animated(frames('torch', 4), 6), sink: 2, lit: [[8, 4]] },
  basket: { ...animated(frames('basket', 4), 6), sink: 2, lit: [[7, 4]] },
  'oil-fire': {
    ...animated(frames('oil-fire', 4), 5),
    sink: 3,
    lit: [
      [12, 8],
      [36, 8],
    ],
  },
  kingfisher: animated(['kingfisher-0', 'kingfisher-0', 'kingfisher-0', 'kingfisher-1'], 40),
  'kingfisher-flight': animated(['kingfisher-2', 'kingfisher-3'], 6),
  frog: animated(['frog-0', 'frog-0', 'frog-0', 'frog-1'], 70),
  'frog-leap': animated(['frog-2', 'frog-0'], 8),
  fish: animated(['fish-0', 'fish-1'], 10),
  flies: animated(frames('fly', 3), 4),
  heron: { file: 'dress/heron-0' },
  'heron-flight': animated(['heron-1', 'heron-0'], 10),
  bats: animated(frames('bat', 4), 5),
  butterflies: animated(['butterfly-0', 'butterfly-1'], 5),
  gecko: animated(['gecko-0', 'gecko-0', 'gecko-1', 'gecko-0', 'gecko-2'], 50),
  doves: animated(frames('dove', 7), 5),
  'tell-dust': animated(['tell-dust-0', 'tell-dust-1'], 10),
  // anchored left, as a gantry stands on the ground under its hung deck's left post
  ...Object.fromEntries(
    ['moat', 'wall', 'burn-a', 'burn-b', 'burn-c', 'hoist', 'lift-top'].map((site) => [
      `gantry-${site}`,
      { file: `dress/gantry-${site}`, anchor: 'left', sink: 2 },
    ]),
  ),
  'tell-burst': animated(['tell-burst-0', 'tell-burst-1'], 8),
};

export const BANTEAY_SREI_DRESS = {
  ...Object.fromEntries(SMALL.map((name) => [name, { sink: 2 }])),
  ...Object.fromEntries(COVERS.map((name) => [name, { sink: 3 }])),
  ...Object.fromEntries(FLAT.map((name) => [name, {}])),
  ...LIT,
  ...PLACED,
};

// `walk` is the deck's surface row in its picture; a hung deck gives a row underfoot
const deck = (walk, sink = 0) => ({ walk, sink });

export const BANTEAY_SREI_DECKS = Object.fromEntries(
  Object.entries({
    bsHangDeck32: deck(0, 1),
    bsHangDeck40: deck(0, 1),
    bsHangDeck48: deck(0, 1),
    bsHangDeck56: deck(0, 1),
    bsPlankBridge: deck(19, 1),
    bsBoat: deck(4, 1),
    bsLintel48: deck(0),
    bsLintel48Tall: deck(0),
    bsLintel64: deck(0),
    bsLintel48Low: deck(0),
    bsLintel64Low: deck(0),
    bsLintel48Mid: deck(0),
    bsScaffold: deck(0),
    bsScaffoldTall: deck(0),
    bsGalleryStub: deck(0),
    bsPier: deck(2),
  }).map(([name, place]) => [name, { file: `decks/${name}`, ...place }]),
);
