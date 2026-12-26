import { numbered } from './beng-mealea-frames.js';
import { FX } from './beng-mealea-fx.js';

const lit = [0, 1, 2, 3, 4, 'gate', 'candles'].flatMap((lamp) => numbered(`heap-lit-${lamp}`, 2));

// the court, out of ChatGPT's finished screen of it (concepts/stages/beng-mealea/scripts/bm_new_court.py)
export const SANCTUARY_PIECES = {
  dress: {
    'heap-road': { anchor: 'left', sink: 32 },
    'heap-pillar-0': {},
    'heap-pillar-1': {},
    'heap-lamp-court-dark': { sink: 1 },
    'heap-offering': { sink: 1 },
  },
  decks: {
    heapLintelLeft: { file: 'decks/heap-lintel-left', walk: 0 },
    heapLintelRight: { file: 'decks/heap-lintel-right', walk: 0 },
  },
  fx: [
    'dress/heap-lamp-gate',
    ...FX.flameLamp,
    ...['halo-lamp', 'her-halo-small'],
    ...FX.smokeOut,
    ...FX.ap,
    ...lit,
    ...numbered('dress/field-candles', 4),
    ...numbered('pass-bat-far', 6),
    ...numbered('heap-moth', 4),
    ...numbered('heap-ember', 4),
    ...numbered('heap-star', 2),
    ...numbered('heap-rising', 2),
    ...['heap-spark', 'heap-ember-halo', 'heap-her-disc', 'heap-hers-left', 'heap-hers-right'],
  ],
};
