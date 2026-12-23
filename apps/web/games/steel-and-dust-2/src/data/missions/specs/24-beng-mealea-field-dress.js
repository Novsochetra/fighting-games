import { FIELD_EAST } from './24-beng-mealea-field-dress-east.js';
import { behindAt, hung, kit, onDeck } from './24-beng-mealea-field-kit.js';

// the landing: the last boat's goods set down on the quay, and a lamp by the foot of the ramp
const LANDING = [
  [-116, 'field-culvert', 160 - 211],
  behindAt('field-landing', -60, 200, 8),
  [-124, 'field-drums'],
  [-92, 'field-fern-1'],
  kit('lip-0', -38),
  [-26, 'field-coil'],
  [2, 'field-tool-bag'],
  [20, 'field-hat'],
];

// the ground's body from the walk line down, in great blocks: their ends are the walls of the pit the ramp crosses
const body = (name, from, to, rise) => [(from + to) / 2, `field-body-${name}`, 184 - rise - 216];

// moss laps over the ramp's foot, and what has fallen lies beside its head
const RAMP = [
  [109, 'field-ramp', 152 - 216],
  body('landing', -104, 62, 0),
  body('floor', 154, 478, -16),
  body('court', 472, 646, 0),
  body('pit', 744, 1042, -16),
  kit('lip-0', 50),
  kit('fern-2', 176),
  [188, 'field-stones-1'],
];

// the heap with the lone door on it stands right behind the boards
const DOOR = [
  behindAt('field-lone-door', 295, 202, -8),
  onDeck('field-chips-0', 254),
  onDeck('field-incense', 268),
  onDeck('field-sawdust', 362),
  onDeck('field-kit-leaves-1', 326),
  [268, 'field-drongo', 123],
];

// under the boards a man was squaring stones by lamplight, out of the sun: his bench, his bag, his lamp. What
// stands there stands two pixels back, or its shadow would lie on the bright lip he finds the floor by
const BACK = 2;
const OLD_FLOOR = [
  kit('root', 246, 11),
  [224, 'field-rain-19'],
  [262, 'frog-off'],
  [270, 'field-mushrooms-0', BACK],
  [330, 'field-saw-horse', BACK],
  // what one strut of the old span stands on
  [368, 'field-bracket', 29],
  [340, 'field-sawdust', BACK],
  kit('fern-0', 305, 7),
  [372, 'field-kit-leaves-0'],
  [402, 'field-gable-tip', 'behind'],
  kit('fern-3', 398),
  kit('lip-1', 420),
];

// the court: the raiders fear the tree, and keep a lamp burning by its roots. Their deck's shade lies on the
// wall behind it all, and the bay beside the tree is left open to fight in
const COURT = [
  behindAt('field-gallery', 491, 208, 0),
  behindAt('field-drain', 508, 216, 0),
  behindAt('field-shade-court', 524, 184, 0),
  behindAt('field-great-tree', 610, 206, 0),
  [586, 'field-toes', 184 - 210],
  [440, 'field-kit-fern-0', -8],
  [496, 'field-kit-leaves-1'],
  onDeck('field-gourd', 489),
  onDeck('field-kit-leaves-0', 520),
  [565, 'field-rain-15'],
  [610, 'field-garland', 66],
];

export const FIELD_DRESS = [
  ...RAMP,
  ...LANDING,
  ...DOOR,
  ...OLD_FLOOR,
  ...COURT,
  ...hung('field-liana', [118, 74], [396, 58], [470, 92], [990, 58]),
  ...FIELD_EAST,
];
