import { numbered } from './beng-mealea-frames.js';
import { FX } from './beng-mealea-fx.js';
import { LAST_GALLERY_FX } from './beng-mealea-roofs-last.js';

const each = (names, look) => Object.fromEntries(names.map((name) => [`roofs-${name}`, look]));
const playing = (name, count, period, place = {}) => ({
  file: `dress/roofs-${name}-0`,
  frames: numbered(`dress/roofs-${name}`, count),
  period,
  ...place,
});

const STANDING = [
  ...['tarp', 'sledge', 'jars', 'buds', 'coil', 'jar'],
  ...['bud-0', 'bud-fallen', 'rubble-0', 'rubble-1'],
  ...['grass-0', 'grass-1', 'grass-2', 'grass-3', 'fern-0', 'fern-1'],
];

export const ROOFS_PIECES = {
  dress: {
    // the whole road with the temple that stands on it, drawn before all else: `sink` rows of it lie under the
    // road's own line
    'roofs-road': { anchor: 'left', sink: 32 },
    ...each(STANDING, { sink: 1 }),
    'roofs-leaves': { sink: 3 },
    // they lie over an edge: all but their first rows hang down before it
    ...each(['moss-0', 'moss-1'], { sink: 9 }),
    'roofs-moss-2': { sink: 14 },
    'roofs-pot': playing('pot', 6, 6, { sink: 1 }),
    'roofs-candle': playing('candle', 4, 7, { sink: 1 }),
    'roofs-lamp': { file: 'dress/roofs-lamp-0', sink: 1 },
  },
  // `walk` is the picture's row the feet stand on
  decks: {
    bmRoofWatch48: { file: 'decks/roofs-watch', walk: 1 },
    bmRoofTrunk96: { file: 'decks/roofs-trunk', walk: 4 },
  },
  // the loose stones' frames, and the lamp lit, are among the dressing's pictures
  fx: [
    ...FX.her,
    ...FX.dripShort,
    ...LAST_GALLERY_FX,
    ...['halo-lamp', 'halo-lamp-small'],
    ...numbered('roofs-water', 3),
    'dress/roofs-lamp-2',
    ...numbered('dress/roofs-weak', 4),
    ...numbered('motes-gold', 4),
    ...numbered('field-leaf-ochre', 6),
    ...numbered('field-leaf-rust', 6),
    ...numbered('field-flutter-gold', 8),
    ...numbered('crossing-egrets', 4),
    ...numbered('smoke', 8),
  ],
  backTextures: [],
};
