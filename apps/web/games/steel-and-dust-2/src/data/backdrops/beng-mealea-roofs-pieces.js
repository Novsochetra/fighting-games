import { numbered } from './beng-mealea-frames.js';
import { FX } from './beng-mealea-fx.js';
import { LAST_GALLERY_FX } from './beng-mealea-roofs-last.js';

const moving =
  (count) =>
  (name, period, place = {}) => ({
    file: `dress/roofs-${name}-0`,
    frames: numbered(`dress/roofs-${name}`, count),
    period,
    ...place,
  });

const four = moving(4);
const six = moving(6);

const plain = (...names) => Object.fromEntries(names.map((name) => [`roofs-${name}`, {}]));

// the big pictures are laid by the rows of the screen (24-beng-mealea-roofs-dress.js), what stands on its
// own sinks a row or two into its roof
export const ROOFS_PIECES = {
  dress: {
    ...plain(
      'gallery',
      'gallery-floor',
      'camp-floor',
      'climb',
      'hall',
      'fig',
      'arcade',
      'last-gallery',
    ),
    ...plain('rubble-arcade', 'last-edge', 'balusters', 'pier', 'over-ledge', 'squeezed'),
    ...plain('joint-wall', 'first-wall', 'second-wall', 'blind-window'),
    ...plain(
      'end',
      'end-west',
      'end-torn',
      'heel',
      'lit-eave',
      'cap-east',
      'drift',
      'bough-0',
      'bough-1',
      'bough-2',
    ),
    'roofs-crowbars': { sink: 2 },
    'roofs-stones-wet': {},
    'roofs-taro': four('taro', 16),
    'roofs-creeper': four('creeper', 15),
    'roofs-cold-fringe': four('cold-fringe', 15),
    // where the roof is too low for the whole one
    'roofs-cold-fringe-16': four('cold-fringe-16', 15),
    'roofs-low-fringe': four('low-fringe', 17),
    'roofs-day-fringe': four('day-fringe', 14),
    'roofs-rope': four('rope', 18),
    'roofs-finials-3': { sink: 2 },
    'roofs-finials-4': { sink: 2 },
    'roofs-pot': {
      file: 'dress/roofs-pot-0',
      frames: numbered('dress/roofs-pot', 8),
      period: 5,
      sink: 2,
    },
    'roofs-krama': four('krama', 11, { sink: 1 }),
    'roofs-lean-to': six('lean-to', 10, { sink: 1 }),
    'roofs-tarp': six('tarp', 13, { sink: 2 }),
    'roofs-tuft': four('tuft', 12, { sink: 2 }),
    'roofs-tall-tuft': four('tall-tuft', 13, { sink: 2 }),
  },
  decks: {
    bmRoofWatch48: { file: 'decks/roofs-watch', walk: 36 },
    bmRoofTrunk96: { file: 'decks/roofs-trunk', walk: 8 },
    bmFigStone48: { file: 'decks/roofs-held-stone', walk: 5 },
    bmRoofStump32: { file: 'decks/roofs-tower', walk: 24 },
  },
  // the weak stones' frames are among the dressing's pictures
  fx: [
    ...FX.her,
    ...FX.dripShort,
    ...FX.flood,
    ...FX.flameCandle,
    ...['flame-lamp-0', 'halo-lamp', 'halo-lamp-small', 'pool-lamp-small'],
    ...['halo-candle', 'pool-candle'],
    'shaft-roof',
    'roofs-ridge-light',
    'roofs-gate-bars',
    'pool-fire-day',
    'halo-fire-day',
    ...LAST_GALLERY_FX,
    ...numbered('dress/roofs-watch-cloth', 6),
    ...numbered('dust-small', 7),
    ...numbered('smoke', 8),
    ...numbered('dress/roofs-weak', 4),
    ...numbered('dress/roofs-motes', 8),
    ...numbered('dress/swifts', 8),
    ...numbered('dress/swift', 4),
    ...numbered('dress/roofs-crown-near', 4),
    ...numbered('dress/roofs-crown-lean', 4),
  ],
  backTextures: [],
};
