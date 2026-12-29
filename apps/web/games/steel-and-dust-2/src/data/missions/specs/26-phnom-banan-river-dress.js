import { gridOf } from './26-phnom-banan-grid.js';

const { at } = gridOf(4);

// each `[offset, piece, where]`; what stands in the river or grips a bank's face is set that many rows
// under the walk line it is measured from
const LANDING = [
  [-156, 'fish-rack', 'behind'],
  [-40, 'rb-tuft'],
  [at(1), 'bank-grass'],
  [at(3) - 6, 'mooring-pole'],
  [at(12) + 2, 'bank-grass-low'],
];

const CREEK = [
  [at(16) + 2, 'rb-dugout'],
  [246, 'wf-earth-roots', -24],
];

// the wheel's channel ends in a stone trough, which runs over
const TERRACE = [
  [at(26), 'rb-trough'],
  [at(26) + 11, 'rb-chute', -48],
  [at(34) + 6, 'rb-rocks-a', -54],
];

const CULVERT = [[948, 'wf-earth', -96]];

const CAMP = [
  [at(53), 'rain-tree'],
  [at(55) + 8, 'rb-cooking'],
];

const LOOKOUT = [
  [at(61) + 8, 'rb-rocks-b', -84],
  [at(66), 'rb-rocks-a', -70],
  [1088, 'wf-earth-roots', -80],
];

export const RIVER_DRESS = [...LANDING, ...CREEK, ...TERRACE, ...CULVERT, ...CAMP, ...LOOKOUT];

// what rides on the water, `[offset, piece, { sink, bob }]`
export const RIVER_FLOATS = [[at(69) + 4, 'rb-raider-boat', { sink: 6, bob: 1 }]];

// what lies on the river's bed: `[offset, piece, the row of its foot]`
export const RIVER_BED = {
  floor: null,
  things: [
    [-250, 'rb-stones-c', 218],
    [-190, 'rb-weed', 217],
    [-120, 'rb-stones-a', 217],
    [-64, 'rb-weed', 216],
    [-20, 'rb-stones-b', 216],
    [at(4), 'rb-stones-a', 218],
    [at(9), 'rb-stones-c', 217],
    [at(12), 'rb-weed', 216],
    [at(18), 'rb-stones-b', 217],
    [at(23), 'rb-stones-c', 218],
    [at(26), 'rb-weed', 217],
    [at(30), 'rb-stones-c', 218],
    [at(28) + 6, 'rb-weed', 216],
    [at(33), 'rb-weed', 217],
    [at(38), 'rb-stones-a', 217],
    [at(41), 'rb-weed', 216],
    [at(46), 'rb-stones-c', 218],
    [at(49) + 4, 'rb-stones-a', 217],
    [at(54), 'rb-sunk-pot', 216],
    [at(50) + 4, 'rb-weed', 217],
    [at(59) + 8, 'rb-stones-b', 218],
    [at(63), 'rb-weed', 217],
    [at(69), 'rb-stones-c', 219],
    [at(71), 'rb-weed', 217],
  ],
  shoals: [
    { x: [470, 540], y: 206, count: 5, ticks: 560, start: 40 },
    { x: [806, 876], y: 206, count: 4, ticks: 640, start: 220 },
  ],
};
