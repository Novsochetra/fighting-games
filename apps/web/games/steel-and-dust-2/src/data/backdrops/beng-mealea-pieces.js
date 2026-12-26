import { CAUSEWAY_PIECES } from './beng-mealea-causeway-pieces.js';
import { CROSSING_PIECES } from './beng-mealea-crossing-pieces.js';
import { FIELD_PIECES } from './beng-mealea-field-pieces.js';
import { BENG_MEALEA_LIFE } from './beng-mealea-life.js';
import { PASSAGES_PIECES } from './beng-mealea-passages-pieces.js';
import { ROOFS_PIECES } from './beng-mealea-roofs-pieces.js';
import { SANCTUARY_PIECES } from './beng-mealea-sanctuary-pieces.js';

const SHARED = { dress: BENG_MEALEA_LIFE, decks: {}, fx: [], backTextures: [] };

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
