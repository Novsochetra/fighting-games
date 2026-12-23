import { CAUSEWAY_FX } from './beng-mealea-causeway-life.js';
import { LAKE_HEAD_FX, RAFT_FX } from './beng-mealea-crossing-raft.js';
import { numbered, ordered } from './beng-mealea-frames.js';
import { FX } from './beng-mealea-fx.js';

const RAIL = ['hood-great', 'hood-right', 'rail-right'];

const playing = (name, count, period, rest) => {
  const frames = numbered(`dress/moat-${name}`, count);

  return { file: frames[0], frames, period, ...rest };
};

// a small animal on a beat of its own: each letter of `order` is one of its frames
const living = (name, order, period) => {
  const frames = ordered(`dress/moat-${name}`, order);

  return { file: frames[0], frames, period, sink: 1 };
};

// what the clear water in the vaults throws up round whoever wades there (render/scene/wade-water.js)
const SPLASHES = [...numbered('ring-shoal', 6), ...numbered('splash-large-shoal', 9)];

// `walk` is the picture's row the feet stand on
export const CAUSEWAY_PIECES = {
  dress: {
    // the whole causeway, from the bank to the end of the ferry's stage, drawn before all that stands on it (bm_scene_causeway_road.py): `sink` rows of it
    // lie under the road's own line
    'moat-road': { anchor: 'left', sink: 32 },
    ...Object.fromEntries(RAIL.map((name) => [`moat-${name}`, { sink: 2, behind: true }])),
    'moat-kingfisher': living('kingfisher', '0000100001022010', 22),
    'moat-snail': living('snail', '01', 40),
    'moat-gong-stand': playing('gong-stand', 8, 11, { anchor: 'left' }),
    'moat-candles-low': playing('candles-low', 4, 6, { sink: 2 }),
    'moat-offering': playing('offering', 4, 7, { sink: 2 }),
    'moat-garland-faded': playing('garland-faded', 6, 15),
    'moat-garland-short': playing('garland-short', 6, 15),
    'moat-hearth': playing('hearth', 8, 5, { sink: 2 }),
    'moat-lamp-bay': playing('lamp-bay', 4, 7, { sink: 0 }),
    'moat-lotus-bowl': { sink: 2 },
    'moat-hide-sledge': { sink: 2 },
    'moat-hide-bamboo': { sink: 2 },
    'moat-hide-lintel': { sink: 2 },
  },
  decks: {
    bmLookout64: { file: 'decks/lookout-64', walk: 1 },
    bmColumn: { file: 'decks/moat-column', walk: 3 },
    bmMooring: { file: 'decks/moat-mooring', walk: 3 },
    bmFloat: { file: 'decks/moat-float', walk: 2, sink: 1 },
    bmCrown64: { file: 'decks/moat-crown', walk: 1 },
    bmGate: { file: 'decks/moat-gate', walk: 20 },
    bmFallen: { file: 'decks/moat-fallen', walk: 4 },
    bmDrum: { file: 'decks/moat-drum', walk: 2 },
    bmEaveLeft: { file: 'decks/moat-eave-left', walk: 1 },
    bmEaveRight: { file: 'decks/moat-eave-right', walk: 1 },
  },
  fx: [
    ...FX.flameCandle,
    'shaft-moat',
    'halo-lamp-small',
    'pool-lamp-small',
    'moat-hall-light',
    ...SPLASHES,
    ...CAUSEWAY_FX,
    ...LAKE_HEAD_FX,
    ...RAFT_FX,
  ],
};
