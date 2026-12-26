import { CROSSING_BEASTS, framed, playing } from './beng-mealea-crossing-beasts.js';
import { LANDING_WATER } from './beng-mealea-crossing-landing.js';
import { RAFT_FX } from './beng-mealea-crossing-raft.js';
import { numbered } from './beng-mealea-frames.js';

// what stands or lies in the moat: the last rows of its picture are what of it is under the water. What
// grows there sways, and rocks as the raft goes by (tile-stirring.js)
const rocking = (name, period) => [
  `crossing-${name}`,
  framed(name, '01230456', { sink: 8, period, stirs: { frames: 3, period: 9 } }),
];

const AFLOAT = [
  rocking('lotus-1', 31),
  rocking('lotus-2', 29),
  rocking('lotus-3', 34),
  rocking('reeds-0', 19),
  rocking('reeds-1', 22),
  ['crossing-naga', { sink: 12 }],
];

const ON_STONE = ['mats', 'gourd', 'coil', 'fern', 'grass', 'leaves', 'offering'].map((name) => [
  `crossing-${name}`,
  { sink: 1 },
]);

export const CROSSING_PIECES = {
  dress: {
    ...Object.fromEntries([...AFLOAT, ...ON_STONE]),
    ...CROSSING_BEASTS,
  },
  // `walk` is the picture's row the feet stand on
  decks: {
    bmLoneLength32: { file: 'decks/crossing-lone-32', walk: 2 },
    bmLoneLength80: { file: 'decks/crossing-lone-80', walk: 3 },
    bmColumnAlone32: { file: 'decks/crossing-column-32', walk: 2 },
    bmLastHead32: { file: 'decks/crossing-head-32', walk: 2 },
    bmSunkBlock32: { file: 'decks/crossing-block-32', walk: 2 },
    bmHeldBlock32: { file: 'decks/crossing-held-32', walk: 75 },
    bmTippedHead24: { file: 'decks/crossing-tipped-24', walk: 1 },
    bmSunkLength40: { file: 'decks/crossing-sunk-40', walk: 1 },
    bmTrapStage32: { file: 'decks/crossing-trap-32', walk: 1 },
    bmFisherStage48: { file: 'decks/crossing-stage-48', walk: 1 },
  },
  fx: [
    ...LANDING_WATER,
    'crossing-gust',
    ...numbered('crossing-egrets', 4),
    ...numbered('crossing-new-pads', 6),
    ...numbered('crossing-drip', 9),
    ...numbered('crossing-drip-low', 9),
    ...RAFT_FX,
    ...numbered('crossing-ring', 6),
    ...playing('dragonfly', '01'),
  ],
};
