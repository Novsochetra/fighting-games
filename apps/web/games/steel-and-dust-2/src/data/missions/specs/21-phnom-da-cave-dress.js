import { gridOf } from './21-phnom-da-grid.js';

const { at } = gridOf(4);

const ROAD_ROW = 184;
// a piece on a face or in the back, by the screen's row its foot is on and the rise of the ground there
const byRow = (x, name, foot, rise) => [x, name, ROAD_ROW - rise - foot];

// the roof's own broken edge over the steps its blocks make, each drawn from the screen's first row down
const BROWS = [
  byRow(171, 'cave-brow-0', 98, 32),
  byRow(357, 'cave-brow-1', 80, 0),
  byRow(621, 'cave-brow-2', 153, 16),
  byRow(813, 'cave-brow-3', 73, 80),
  byRow(951, 'cave-brow-4', 89, 48),
  byRow(1115, 'cave-brow-5', 72, 64),
];

// stones worn out of the piers' upright sides, facing left (`l`) or right
const KNOBS = [
  byRow(at(8) + 2, 'cave-knob-r0', 178, 32),
  byRow(at(12) - 2, 'cave-knob-l1', 177, 32),
  byRow(at(16) + 2, 'cave-knob-r2', 162, 0),
  byRow(at(26) + 1, 'cave-knob-r0', 180, 48),
  byRow(at(30) - 2, 'cave-knob-l2', 183, 48),
  byRow(at(32) + 2, 'cave-knob-r1', 173, 48),
  byRow(at(35), 'cave-knob-l1', 171, 48),
  byRow(at(47) + 2, 'cave-knob-r2', 177, 64),
  byRow(at(61) - 2, 'cave-knob-l1', 180, 48),
  byRow(at(63) + 2, 'cave-knob-r0', 171, 64),
  byRow(at(69) - 2, 'cave-knob-l2', 181, 64),
  byRow(at(71) - 2, 'cave-knob-l0', 62, 64),
  byRow(at(71) - 2, 'cave-knob-l1', 116, 64),
];

// the hole he fell by, the rain that comes down it off its red rim, and what fell with him
const LANDING = [
  byRow(56, 'cave-mouth', 72, 48),
  [30, 'cave-pour', -2],
  [52, 'cave-thread', -2],
  byRow(98, 'cave-green-1', 58, 48),
  [62, 'cave-heap'],
  byRow(-5, 'cave-end', 142, 48),
  [122, 'cave-spire-2'],
  [84, 'cave-run-2', -46],
  [102, 'cave-crack-1', -44],
  [70, 'cave-rust-0', -52],
  byRow(at(8) + 6, 'cave-rust-1', 62, 32),
  // flowstone let down over the joint of the shaft's mouth and the roof
  byRow(at(7), 'cave-veil-3', 50, 32),
  // drapery let down among the plain teeth of the shaft's floor
  byRow(10, 'cave-veil-5', 183, 48),
  byRow(38, 'cave-veil-6', 185, 48),
];

const CAMP = [
  byRow(at(10) + 22, 'cave-veil-0', 93, 32),
  byRow(at(8) + 2, 'cave-veil-2', 54, 32),
  byRow(at(12) + 6, 'cave-bat-far', 74, 32),
  byRow(at(12) + 13, 'cave-bat-mid', 74, 32),
  byRow(at(13) + 3, 'cave-bat-near', 71, 32),
  byRow(at(13) + 11, 'cave-bat-mid', 68, 32),
  // green where the crack lets the day in
  byRow(at(13) + 5, 'cave-green-2', 44, 32),
  byRow(at(17) + 2, 'cave-green-0', 57, 0),
  [192, 'cave-fire'],
  [216, 'cave-rust-2', -18],
  [239, 'cave-run-0', -57],
];

// the skirts of fallen stone the piers stand in, over the first flood
const FEET = [
  byRow(296, 'cave-foot-0', 200, 0),
  byRow(374, 'cave-foot-1', 200, 16),
  byRow(503, 'cave-foot-2', 200, 48),
  byRow(593, 'cave-foot-3', 200, 32),
  byRow(998, 'cave-foot-4', 200, 64),
  byRow(1116, 'cave-foot-5', 200, 64),
  byRow(102, 'cave-foot-6', 200, 48),
];

// the arch stands on a pier of its own on the left and, on the right, under the great column
const SUMP = [
  byRow(at(15), 'cave-crack-day', 136, 48),
  [at(21) + 4, 'cave-pillar-0', 64],
  byRow(335, 'cave-arch', 186, 0),
  byRow(325, 'cave-slab', 194, 0),
  [at(17) - 4, 'cave-frog'],
  byRow(401, 'cave-ledge-0', 130, 32),
  byRow(at(23), 'cave-rust-0', 38, 16),
];

// the cell's outcrop stands on the cell floor with the floor's own plane, nothing in front of it
const CELL = [
  [504, 'cave-cell', -36],
  [462, 'cave-candle'],
  [494, 'cave-candle'],
  [553, 'cave-caps'],
  byRow(561, 'cave-veil-4', 123, 48),
  [at(34) + 4, 'cave-moss-1', -6],
  byRow(at(24), 'cave-veil-1', 83, 32),
  byRow(at(27) - 2, 'cave-veil-2', 36, 48),
];

const SQUEEZE = [
  byRow(at(36) + 5, 'cave-lamp', 130, 32),
  byRow(at(38) + 2, 'cave-cascade', 110, 8),
  byRow(674, 'cave-hollow', 74, 8),
  byRow(at(37) + 4, 'cave-rust-1', 78, 32),
  byRow(at(43), 'cave-rust-0', 56, 40),
  byRow(679, 'cave-boss', 184, 24),
  [at(42) + 9, 'cave-spire-0'],
  byRow(at(42) + 8, 'cave-veil-0', 122, 24),
  [at(36) + 10, 'cave-run-1', -56],
  [at(41), 'cave-rust-2', -34],
  byRow(at(43) + 6, 'cave-roots-1', 107, 40),
  [at(40) + 6, 'cave-puddle-1'],
  byRow(706, 'cave-weep', 178, 40),
  // the roof's one joint that runs, and the moss that lives by it
  byRow(592, 'cave-weep', 64, 32),
  byRow(588, 'cave-green-1', 53, 32),
];

const CHAMBER = [
  byRow(904, 'cave-chimney', 92, 48),
  [at(49) - 2, 'cave-torch'],
  [at(46) + 8, 'cave-pillar-2'],
  byRow(764, 'cave-basin', 80, 64),
  [at(50) + 5, 'cave-frond-1'],
  [at(53) + 8, 'cave-spire-2'],
  byRow(at(52), 'cave-run-3', 132, 80),
  [at(56) + 12, 'cave-puddle-0'],
  [at(62), 'cave-rust-2', -40],
  // the shaft behind the hoist, the roof's rim on its left, and the raiders' recess in the right wall
  byRow(956, 'cave-hoist-recess', 138, 48),
  byRow(at(61) + 4, 'cave-hoist-lip', 52, 64),
  byRow(at(69) + 14, 'cave-veil-1', 70, 64),
  byRow(at(68) + 5, 'cave-veil-2', 56, 64),
  byRow(1046, 'cave-veil-6', 176, 64),
  byRow(1090, 'cave-veil-5', 180, 64),
  byRow(1120, 'cave-ledge-1', 114, 64),
  [1112, 'cave-torch'],
  byRow(1124, 'cave-rift', 190, 64),
];

export const CAVE_DRESS = [BROWS, KNOBS, FEET, LANDING, CAMP, SUMP, CELL, SQUEEZE, CHAMBER].flat();
