import { CROSSING_BEASTS, framed, playing } from './beng-mealea-crossing-beasts.js';
import { RAFT_FX } from './beng-mealea-crossing-raft.js';
import { numbered } from './beng-mealea-frames.js';

// what stands or lies in the moat: the last rows of its picture are what of it is under the water
const FLOATING = { sink: 12 };

// cut by concepts/stages/beng-mealea/scripts/bm_scene_crossing_dress.py. What grows there sways, and
// rocks as the raft goes by (tile-stirring.js)
const rocking = (name, period) => [
  `crossing-${name}`,
  framed(name, '01234567', { ...FLOATING, period, stirs: { frames: 4, period: 9 } }),
];

const AFLOAT = [
  rocking('lotus-1', 31),
  rocking('lotus-2', 29),
  rocking('lotus-3', 34),
  rocking('reeds-0', 19),
  rocking('reeds-1', 22),
  ['crossing-roost', { sink: 2 }],
  ['crossing-naga', { sink: 17 }],
  [
    'crossing-lift-net',
    framed('lift-net', '001122221100334455', { period: 9, sink: 14, anchor: 'left' }),
  ],
];

// it flies from a pole at its left edge
const STREAMER = framed('streamer', '012345', { period: 6, sink: 9, anchor: 'left' });

const CATCH = framed('catch', '012345', { period: 13 });

// `walk` is the picture's row the feet stand on
const deck = (name) => ({ file: `decks/crossing-${name}`, walk: 11 });

export const CROSSING_PIECES = {
  dress: {
    ...Object.fromEntries(AFLOAT),
    ...CROSSING_BEASTS,
    'crossing-streamer': STREAMER,
    'crossing-catch': CATCH,
  },
  decks: {
    bmLoneLength32: deck('lone-32'),
    bmLoneLength80: deck('lone-80'),
    bmColumnAlone32: deck('column-32'),
    bmLastHead32: deck('head-32'),
    bmSunkBlock32: deck('block-32'),
    bmHeldBlock32: deck('held-32'),
    bmTippedHead24: deck('tipped-24'),
    bmSunkLength40: deck('sunk-40'),
    bmTrapStage32: { file: 'decks/crossing-trap-32', walk: 17 },
    bmFisherStage48: { file: 'decks/crossing-stage-48', walk: 30 },
  },
  fx: [
    ...numbered('crossing-landing-water', 3),
    'crossing-gust',
    ...numbered('crossing-egrets', 4),
    ...[0, 1, 2, 3, 4, 5, 6, 7].flatMap((patch) => numbered(`crossing-pads-${patch}`, 2)),
    ...numbered('crossing-drip', 9),
    ...numbered('crossing-drip-low', 9),
    ...numbered('crossing-smoke', 4),
    ...numbered('crossing-tussock', 4),
    ...numbered('crossing-raft-gold', 3),
    ...RAFT_FX,
    ...numbered('ring', 6),
    ...playing('crossing-rower', '0123'),
    ...playing('dragonfly', '0123'),
  ],
};
