import { numbered, ordered } from './beng-mealea-frames.js';
import { FX } from './beng-mealea-fx.js';
import { COALS_LAST } from './beng-mealea-sanctuary-lamps.js';

// the frog and the bat move as every zone's do (beng-mealea-life.js)
const playing = (name, order, period) => ({
  file: `dress/${name}-0`,
  frames: ordered(`dress/${name}`, order),
  period,
});

// single leaves and petals, their feet on the walk line
const lying = (names) => Object.fromEntries(names.map((name) => [`heap-${name}`, { sink: 1 }]));

// a row over the walk line and eight under it, over the kit's own lip
const walks = (levels) =>
  Object.fromEntries(levels.map((level) => [`heap-walk-${level}`, { sink: 8 }]));

// the court's own stones and what was left there, cut by
// concepts/stages/beng-mealea/scripts/bm_scene_sanctuary.py
export const SANCTUARY_PIECES = {
  dress: {
    'heap-pillar-0': { behind: true },
    'heap-pillar-1': { behind: true },
    'heap-tipped': { behind: true },
    'heap-court-face': {},
    'heap-spout': {},
    'heap-fig-root': {},
    'heap-hoist-mouth': {},
    'heap-tackle': {},
    'heap-altar': {},
    'heap-lamp-gate': {},
    ...walks(['rim', 'step-left', 'court', 'step-right', 'gate']),
    'heap-frog': playing('heap-frog', '0323032303230010', 9),
    'heap-bat': playing('heap-bat', '0011001100220011001134443100', 16),
    ...lying(['leaf-0', 'leaf-1', 'leaf-2', 'petal-0', 'petal-1']),
    // drawn with the kit of its ground (bm_kit_heap_dress.py)
    'heap-kit-straw-1': { sink: 1 },
  },
  decks: {
    heapLintelLeft: { file: 'decks/heap-lintel-left', walk: 13 },
    heapLintelRight: { file: 'decks/heap-lintel-right', walk: 13 },
  },
  fx: [
    ...FX.flameLamp,
    ...FX.flameCandle,
    ...['halo-lamp', 'her-halo-small'],
    ...FX.smokeOut,
    ...FX.ap,
    ...numbered('heap-moth', 4),
    ...numbered('heap-gleam', 6),
    ...numbered('heap-ember', 4),
    ...numbered('heap-candles', 4),
    ...numbered('dress/heap-tuft', 4),
    ...numbered('heap-flock', 6),
    ...numbered('heap-spring', 6),
    ...['court', 'gate', 'adit'].flatMap((bay) => numbered(`heap-bank-${bay}`, 8)),
    ...['court', 'gate'].flatMap((bay) => numbered(`heap-glint-${bay}`, 6)),
    ...COALS_LAST.map((lamp) => `heap-lit-ember-${lamp}`),
    ...[
      'star-0',
      'star-1',
      'moonlight',
      'rising-0',
      'rising-1',
      'spark',
      'ember-halo',
      'her-disc',
      'moonbeam',
    ].map((name) => `heap-${name}`),
    ...[0, 1, 2, 3, 4, 'gate', 'adit', 'hoist', 'candles'].flatMap((lamp) =>
      numbered(`heap-lit-${lamp}`, 2),
    ),
    'heap-lit-adit-low',
    ...['left', 'right'].map((side) => `heap-hers-${side}`),
  ],
};
