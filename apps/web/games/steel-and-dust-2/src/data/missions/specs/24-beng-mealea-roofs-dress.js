import { colsFrom } from './24-beng-mealea-grid.js';
import { CREST } from './24-beng-mealea-roofs-ground.js';
import { ROOFS_SET } from './24-beng-mealea-roofs-set.js';

const col = colsFrom(0);
// what stands on the floor of an open gallery, under the roof the road runs on
const under = (rise, floor, list) => list.map(([at, name]) => [at, name, floor - rise]);

// up off the scaffold: the raiders' water, and the ridge as it was
const FIRST_ROOF = [
  [-116, 'roof-mats'],
  [-86, 'roof-coil'],
  [-66, 'roof-gourd'],
  [-54, 'roof-chips-1'],
  [2, 'roofs-finials-3'],
  [-48, 'roofs-tuft'],
  [100, 'roof-chips-0'],
  [121, 'roofs-tall-tuft'],
  [168, 'roof-finial'],
];

const ARCADE = under(64, -16, [
  [30, 'roof-leaves-1'],
  [58, 'roof-stones-2'],
  [104, 'roofs-tuft'],
]);

// what fell with the vault lies in the cold where the day comes in
const FIRST_BAY = [
  [200, 'roofs-drift'],
  [238, 'pass-chips-0'],
  [264, 'pass-fern-1'],
  [283, 'pass-puddle-28'],
];

const SECOND_ROOF = [
  [300, 'roof-chips-0', 'top'],
  [342, 'roof-moss', 'top'],
  [438, 'roof-fern', CREST],
  [502, 'roofs-tuft', 'top'],
];

const GALLERY = [
  [320, 'pass-lamp-floor-dark'],
  [378, 'pass-chips-0'],
  [424, 'bat-hang', 'hang'],
  [422, 'roofs-low-fringe', 'hang'],
];

const SIDE_ROOF = [
  [566, 'roofs-krama', 'top'],
  [536, 'roofs-tuft', 'top'],
  [536, 'roofs-low-fringe', 'hang'],
  [533, 'roofs-stones-wet'],
  [577, 'roofs-taro'],
];

const SECOND_BAY = [
  // the one lamp down here that still burns, by the way back up
  [592, 'pass-lamp-shelf', 19],
  [654, 'pass-chips-0'],
  [701, 'roofs-creeper', 'hang'],
  [696, 'roofs-tuft', 'top'],
];

const CAMP = [
  [712, 'roofs-tall-tuft', 'top'],
  [803, 'roofs-pot', 'top'],
  [854, 'roofs-lean-to', 'top'],
];

// the raiders keep what they have cut out of the walls down here, ready to go
const UNDER_CAMP = [
  [676, 'roofs-tuft'],
  [764, 'pass-carvings'],
  [792, 'pass-lamp-floor'],
  [810, 'roofs-crowbars'],
  [690, 'pass-leaves-1'],
  [874, 'pass-chips-0'],
  [724, 'roofs-low-fringe', 'hang'],
  [742, 'roofs-rope', 'hang'],
  [826, 'roofs-cold-fringe', 'hang'],
  [866, 'roofs-day-fringe', 'hang'],
  [906, 'roofs-tuft'],
];

// the lamp that lights by itself, before the ridge that gives way: nothing stands on that (columns 63 to
// 68), or it would hang in the air as it goes
const SAG = [
  [938, 'roofs-finials-4'],
  [971, 'roofs-tall-tuft'],
  [984, 'roof-lamp-pole-dark'],
  [1096, 'roof-stones-0'],
  [col(70), 'roof-finial-fallen'],
  [1144, 'roofs-tall-tuft'],
  [1004, 'roofs-cold-fringe-16', 'hang'],
  [962, 'roofs-low-fringe', 'hang'],
  [1112, 'roofs-low-fringe', 'hang'],
  [1133, 'roofs-rope', 'hang'],
];

// who lives up here: none of them minds the raiders any more
const HOME = [
  [92, 'squirrel'],
  [178, 'dove-off', -2],
  [236, 'monitor', 'top', -2],
  [1000, 'squirrel'],
  [728, 'dove-off', 'top', -2],
  [456, 'butterfly-gold', 104],
  [608, 'butterfly-pale', 92],
  [124, 'butterfly-orange', 24],
  [1098, 'butterfly-pale', 26],
];

export const ROOFS_DRESS = [
  ...ROOFS_SET,
  ...FIRST_ROOF,
  ...ARCADE,
  ...FIRST_BAY,
  ...SECOND_ROOF,
  ...GALLERY,
  ...SIDE_ROOF,
  ...SECOND_BAY,
  ...CAMP,
  ...UNDER_CAMP,
  ...SAG,
  ...HOME,
];
