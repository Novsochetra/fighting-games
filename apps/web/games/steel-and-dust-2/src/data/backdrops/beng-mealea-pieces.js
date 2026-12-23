import { CAUSEWAY_PIECES } from './beng-mealea-causeway-pieces.js';
import { CROSSING_PIECES } from './beng-mealea-crossing-pieces.js';
import { FIELD_PIECES } from './beng-mealea-field-pieces.js';
import { numbered } from './beng-mealea-frames.js';
import { BENG_MEALEA_LIFE } from './beng-mealea-life.js';
import { PASSAGES_PIECES } from './beng-mealea-passages-pieces.js';
import { BENG_MEALEA_PROPS } from './beng-mealea-props.js';
import { ROOFS_PIECES } from './beng-mealea-roofs-pieces.js';
import { SANCTUARY_PIECES } from './beng-mealea-sanctuary-pieces.js';

const playing = (names, period) => ({
  file: `dress/${names[0]}`,
  frames: names.map((name) => `dress/${name}`),
  period,
});

const SHARED = {
  dress: {
    ...BENG_MEALEA_LIFE,
    ...BENG_MEALEA_PROPS,
    'dove-tell': playing(['dove-0', 'dove-1', 'dove-2'], 8),
    'dove-flight': playing(['dove-3', ...numbered('dove-fly', 6)], 5),
  },
  decks: {},
  fx: [],
  backTextures: [],
};

const ALL = [
  SHARED,
  CAUSEWAY_PIECES,
  CROSSING_PIECES,
  FIELD_PIECES,
  ROOFS_PIECES,
  PASSAGES_PIECES,
  SANCTUARY_PIECES,
];

const listed = (key) => [...new Set(ALL.flatMap((pieces) => pieces[key] ?? []))];
const joined = (key) => Object.assign({}, ...ALL.map((pieces) => pieces[key]));

// the pictures of the whole road: each zone names its own in a file of its own, its `dress`, its
// `decks`, its light on black (`fx`) and its back walls' paintings (`backTextures`)
export const BENG_MEALEA_PIECES = {
  dress: joined('dress'),
  decks: joined('decks'),
  fx: listed('fx'),
  backTextures: listed('backTextures'),
};
