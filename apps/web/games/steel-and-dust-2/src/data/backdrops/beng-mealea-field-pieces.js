import { FIELD_LAMP_FX } from './beng-mealea-field-lamps.js';
import { FIELD_LIGHT_FX } from './beng-mealea-field-lights.js';
import { numbered, ordered } from './beng-mealea-frames.js';
import { FX } from './beng-mealea-fx.js';

const each = (names, look) => Object.fromEntries(names.map((name) => [name, look]));

const drongo = (name) => ({
  file: `dress/${name}-0`,
  frames: ordered(`dress/${name}`, '0000100002220010'),
  period: 17,
});

const rain = (wide) => ({
  file: `dress/field-rain-${wide}-0`,
  frames: numbered(`dress/field-rain-${wide}`, 3),
  period: 16,
  sink: 13,
});

const BODY = ['landing', 'floor', 'court', 'pit'].map((name) => `body-${name}`);
const BEHIND = [
  'landing',
  'lone-door',
  'gallery',
  'drain',
  'brink',
  'great-tree',
  'library',
  'croft-wall',
  'croft-day',
  'pit',
  'undercourt',
  'breach',
  'lookout-props',
];
// what the ground's kit leaves to be laid by hand: moss over its lip, ferns, litter
const KIT = [
  ...numbered('lip', 3),
  ...['fern-0', 'fern-2', 'fern-3'],
  ...numbered('leaves', 3),
  ...['root', 'back-vault-lit'],
];

export const FIELD_PIECES = {
  dress: {
    ...each(
      [...BEHIND, ...BODY, 'culvert', 'ramp', 'trestle', 'toes', 'climb', 'crane', 'bracket'].map(
        (name) => `field-${name}`,
      ),
      {},
    ),
    ...each(
      KIT.map((name) => `field-kit-${name}`),
      {},
    ),
    ...each(['field-liana-58', 'field-liana-74', 'field-liana-92'], {}),
    'field-shade-court': { file: 'fx/field-shade-court' },
    ...each(['field-rice', 'field-gable'], { sink: 1 }),
    ...each(['field-bundle', 'field-cart'], { sink: 2 }),
    'field-basin': {
      file: 'dress/field-basin-0',
      frames: numbered('dress/field-basin', 6),
      period: 5,
    },
    'field-spring': {
      file: 'dress/field-spring-0',
      frames: numbered('dress/field-spring', 6),
      period: 5,
    },
    // rain in the paving: its water stands level with the walk line
    ...Object.fromEntries([15, 19].map((wide) => [`field-rain-${wide}`, rain(wide)])),
    'field-drongo': drongo('field-drongo'),
    'field-drongo-west': drongo('field-drongo-west'),
    'field-krama': {
      file: 'dress/field-krama-0',
      frames: numbered('dress/field-krama', 4),
      period: 9,
    },
  },
  decks: {
    fieldBoards64: { file: 'decks/field-boards-64', walk: 1 },
    fieldBoards112: { file: 'decks/field-boards-112', walk: 1 },
    fieldHigh160: { file: 'decks/field-high-160', walk: 1 },
    fieldLookout48: { file: 'decks/field-lookout-48', walk: 1 },
    fieldShelf48: { file: 'decks/field-shelf-48', walk: 47, sink: 1 },
  },
  fx: [
    ...FIELD_LIGHT_FX,
    ...FIELD_LAMP_FX,
    ...FX.dripShort,
    ...numbered('drip-mid', 10),
    ...numbered('dapple-wall', 4),
    ...numbered('motes-gold', 4),
    ...numbered('ring', 6),
    ...numbered('splash-large', 9),
    ...numbered('field-leaf-ochre', 6),
    ...numbered('field-leaf-rust', 6),
    'dress/field-hung-block',
    ...numbered('field-flutter-gold', 8),
    ...numbered('field-flutter-orange', 8),
    ...numbered('dress/field-dragonfly', 4),
    ...numbered('dress/field-hornbill', 6),
    ...numbered('dress/field-deer', 6),
    ...numbered('field-pool', 6),
    ...numbered('field-sunk', 6),
    ...numbered('field-fish', 2),
    ...numbered('field-silk', 4),
    ...numbered('field-swifts', 14),
  ],
};
