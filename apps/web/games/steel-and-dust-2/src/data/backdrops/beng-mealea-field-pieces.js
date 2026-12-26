import { LANDING_WATER } from './beng-mealea-crossing-landing.js';
import { FIELD_LAMP_FX } from './beng-mealea-field-lamps.js';
import { FIELD_LIGHT_FX } from './beng-mealea-field-lights.js';
import { numbered } from './beng-mealea-frames.js';
import { FX } from './beng-mealea-fx.js';

const each = (names, look) => Object.fromEntries(names.map((name) => [name, look]));

export const FIELD_PIECES = {
  dress: {
    // the whole road with the temple that stands on it, drawn before all else: `sink` rows of it lie under the
    // road's own line
    'field-road': { anchor: 'left', sink: 32 },
    ...each(['field-planks', 'field-rice', 'field-gable', 'field-cart', 'field-crane'], {
      sink: 2,
    }),
    ...each(['field-tray', 'field-lotus-pot'], { sink: 1 }),
    ...each(['field-creeper-60', 'field-creeper-76', 'field-creeper-92'], {}),
  },
  // `walk` is the picture's row the feet stand on
  decks: {
    fieldBoards64: { file: 'decks/field-boards-64', walk: 1 },
    fieldBoards112: { file: 'decks/field-boards-112', walk: 1 },
    fieldHigh160: { file: 'decks/field-high-160', walk: 1 },
    fieldLookout48: { file: 'decks/field-lookout-48', walk: 1 },
    fieldShelf48: { file: 'decks/field-shelf-48', walk: 47, sink: 1 },
  },
  fx: [
    ...LANDING_WATER,
    ...FIELD_LIGHT_FX,
    ...FIELD_LAMP_FX,
    ...FX.dripShort,
    ...numbered('motes-gold', 4),
    ...numbered('ring', 6),
    ...numbered('splash-large', 9),
    ...numbered('field-leaf-ochre', 6),
    ...numbered('field-leaf-rust', 6),
    'dress/field-hung-block',
    ...numbered('field-flutter-gold', 8),
    ...numbered('field-flutter-orange', 8),
    ...numbered('dress/dragonfly', 2),
    ...numbered('crossing-egrets', 4),
    ...numbered('field-water', 3),
    ...numbered('field-silk', 4),
  ],
};
