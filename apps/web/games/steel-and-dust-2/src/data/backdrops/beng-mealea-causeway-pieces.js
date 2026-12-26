import { CAUSEWAY_FX } from './beng-mealea-causeway-life.js';
import { RAFT_FX } from './beng-mealea-crossing-raft.js';
import { numbered, ordered } from './beng-mealea-frames.js';
import { FX } from './beng-mealea-fx.js';

// a fire or a small animal on a beat of its own: each letter of `order` is one of its frames
const living = (name, order, period) => {
  const frames = ordered(`dress/moat-${name}`, order);

  return { file: frames[0], frames, period, sink: 1 };
};

const kingfisher = (order, period) => {
  const frames = ordered('dress/kingfisher', order);

  return { file: frames[0], frames, period, sink: 1 };
};

// what the clear water in the vaults throws up round whoever wades there (render/scene/wade-water.js)
const SPLASHES = [...numbered('ring-shoal', 6), ...numbered('splash-large-shoal', 9)];

// `walk` is the picture's row the feet stand on
export const CAUSEWAY_PIECES = {
  dress: {
    // the whole causeway, from the bank to the end of the ferry's stage, drawn before all that stands on
    // it: `sink` rows of it lie under the road's own line
    'moat-road': { anchor: 'left', sink: 32 },
    'moat-hood-great': { sink: 2, behind: true },
    'moat-new-fern-0': { sink: 2 },
    'moat-kingfisher': kingfisher('0000100001022010', 22),
    'moat-gong-stand': { anchor: 'left' },
    'moat-hearth': living('hearth', '0121', 7),
    'moat-lamp-bay': { sink: 0 },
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
    bmGate: { file: 'decks/moat-gate', walk: 10 },
    bmFallen: { file: 'decks/moat-fallen', walk: 2 },
    bmDrum: { file: 'decks/moat-drum', walk: 2 },
    bmEaveLeft: { file: 'decks/moat-eave-left', walk: 2 },
    bmEaveRight: { file: 'decks/moat-eave-right', walk: 2 },
  },
  fx: [
    ...FX.flameCandle,
    'halo-lamp-small',
    'pool-lamp-small',
    ...SPLASHES,
    ...CAUSEWAY_FX,
    ...RAFT_FX,
  ],
};
