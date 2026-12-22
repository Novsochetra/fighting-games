import { HILL_BRIDGE } from './21-phnom-da-bridge.js';

const ROAD_ROW = 184;

// a piece set by the screen's own rows, not by the ground it happens to stand before: its middle,
// the row its foot stands on, and the rise of the ground at that middle
const hungAt = (name, middle, foot, rise) => [middle, name, 'behind', ROAD_ROW - rise - foot];
// and one laid on the ground's own face: where the quarrymen sawed it sheer
const sawnAt = (name, middle, rise) => [middle, name, ROAD_ROW - rise - 188];

const WALLS = [
  hungAt('cut-wall-gallery', 130, 216, 64),
  hungAt('cut-wall-gully', 307, 216, 0),
  hungAt('cut-wall-yard', 876, 216, 64),
  hungAt('cut-hung-gully', 307, 112, 0),
  hungAt('cut-hung-yard', 876, 128, 64),
];

// where the bridge lands: somebody's candles, still burning
const RED_BANK = [
  sawnAt('cut-sawn-bank', 64, 64),
  [14, 'cut-vine-2', -38],
  [30, 'cut-fern-1'],
  [46, 'cut-shrine'],
  [62, 'cut-flower-0'],
  [72, 'cut-vine-1', -21],
];

// the trough's shelf grows out of an uncut stub on the block and stands on its timber
const FIRST_BENCH = [
  sawnAt('cut-sawn-gallery', 184, 64),
  [104, 'lantern', 'hang'],
  [84, 'cut-leaves-0'],
  [170, 'cut-moss-2', -13],
  [198, 'cut-corbel'],
  [200, 'cut-vine-2', 10],
  [240, 'cut-fern-0'],
  [234, 'cut-vine-0', -11],
  [266, 'cut-vine-1', -21],
  [280, 'cut-fern-1'],
];

const GULLY = [
  sawnAt('cut-sawn-crate', 272, 40),
  hungAt('cut-fall', 320, 181, 0),
  hungAt('cut-vine-1', 299, 80, 0),
  [300, 'cut-boulder-0'],
  [360, 'cut-moss-0', -4],
  [376, 'cut-fern-1'],
  [318, 'cut-kingfisher', 'top'],
];

const KNOLL = [
  [410, 'cut-fig-wind'],
  sawnAt('cut-fig-root', 450, 48),
  [426, 'cut-fern-0'],
  [417, 'cut-hearth', -58],
  [390, 'cut-vine-1', -21],
  [440, 'cut-vine-0', -11],
];

const SECOND_BENCH = [
  hungAt('cut-root-curtain', 520, 184, 48),
  sawnAt('cut-sawn-ramp', 624, 48),
  [506, 'cut-crane'],
  [560, 'cut-chips-1'],
  [474, 'cut-puddle-1'],
  [588, 'cut-boulder-1'],
  [596, 'cut-vine-2', -38],
  [616, 'cut-socket', -40],
];

const TUNNEL = [
  [688, 'cut-spur-beam', ROAD_ROW - 32 - 108],
  [684, 'lantern', 'hang'],
  [704, 'cut-roller'],
  [680, 'cut-moss-1', -9],
  [698, 'cut-vine-0', -11],
  [722, 'cut-jar-0'],
  [717, 'cut-chute', ROAD_ROW - 32 - 72],
  [636, 'cut-vine-2', 34],
  [728, 'cut-vine-1', 59],
];

const SMITHY = [
  sawnAt('cut-sawn-camp', 768, 72),
  hungAt('cut-fern-1', 799, 84, 64),
  [912, 'cut-half-cut'],
  [841, 'cut-forge'],
  [799, 'cut-anvil'],
  [800, 'cut-moss-1', -9],
  [936, 'cut-vine-1', -21],
];

const YARD = [
  hungAt('cut-scaffold', 992, 168, 48),
  hungAt('cut-krama', 1050, 109, 32),
  sawnAt('cut-sawn-low', 1000, 48),
  sawnAt('cut-sawn-end', 1145, 112),
  [1008, 'cut-crack-1', -38],
  [1022, 'cut-puddle-0'],
  [1026, 'cut-fern-0'],
  [1088, 'frog-shy'],
  [1142, 'cut-vine-2', -38],
];

export const CUT_DRESS = [
  ...HILL_BRIDGE.dress,
  ...WALLS,
  ...RED_BANK,
  ...FIRST_BENCH,
  ...GULLY,
  ...KNOLL,
  ...SECOND_BENCH,
  ...TUNNEL,
  ...SMITHY,
  ...YARD,
];
