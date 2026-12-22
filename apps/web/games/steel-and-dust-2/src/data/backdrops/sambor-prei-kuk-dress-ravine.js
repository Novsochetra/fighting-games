import { ON_SHADOW, animated, beats, frames } from './sambor-prei-kuk-dress-kit.js';

// what the wind leans, each kind to a beat of its own
const swaying = (names, order, period) =>
  Object.fromEntries(
    names.map((name) => [
      `${name}-sway`,
      animated(beats(`${name}-sway`, order), period, ON_SHADOW),
    ]),
  );

// sand off a rim in spells, named by how far it falls, its little heap a row into the turf
const RUNNING = [0, 1, 2, 3, 4, 5, 6, 7];
const SPELL = [8, 9, 10, 11, ...RUNNING, ...RUNNING, ...RUNNING, ...RUNNING, 12, 13, 14, 15];
const SAND = [...SPELL, ...Array.from({ length: 22 }, () => 16)];

const sand = (tall) => [
  `ra-sand-${tall}`,
  animated(
    SAND.map((frame) => `ra-sand-${tall}-${frame}`),
    5,
    { sink: 2 },
  ),
];

// laid from its spot on, its first row on the walk line and the rest down the face (`tall`)
const shade = (tall) => ({ anchor: 'left', sink: tall });

// a dust devil spins up, walks a little way and dies, and the bed lies still a good while after
const DEVIL = [
  ...Array.from({ length: 20 }, (_, i) => `ra-devil-${i}`),
  ...Array.from({ length: 26 }, () => 'ra-devil-20'),
];

// what lies flat on a rock face, set by how far its foot is under the walk line
const FACES = [
  'ra-split-a',
  'ra-split-b',
  'ra-split-c',
  'ra-fault-a',
  'ra-fault-b',
  'ra-seep-a',
  'ra-seep-b',
];

// straw over an end, and bare rock behind one
const ENDS = ['ra-hem-r-a', 'ra-hem-r-b', 'ra-hem-l-a', 'ra-hem-l-b'];
const BROKEN = ['ra-crest-cave', 'ra-crest-arch', 'ra-lookout-wall', 'ra-cave-end'];
// stones that jut out of a hollow's straight wall
const LET_IN = ['ra-let-in-a', 'ra-let-in-b'];

// the Ravine's own pieces (concepts/stages/sambor-prei-kuk/scripts/sp_zone_ravine.py)
export const RAVINE_PIECES = {
  ...Object.fromEntries(
    [...FACES, ...ENDS, ...BROKEN, ...LET_IN, 'ra-ledge-a', 'ra-ledge-b'].map((name) => [name, {}]),
  ),
  'ra-cast-crown': shade(9),
  'ra-cast-tree': shade(53),
  'ra-cast-deck': shade(23),
  'ra-cast-tower': shade(21),
  // the shade of a hollow and the light in it, laid on its wall
  'ra-cavern': { glaze: true },
  'ra-nook': { glaze: true },
  'ra-hollow-wide': { glaze: true },
  'ra-hollow-day': { glaze: true },
  // the cavern's end in the open, its last row under the bed's straw
  'ra-return': { sink: 1 },
  // its near side, laid from the ledge's end on, where its courses stand out into the dark
  'ra-jamb': { anchor: 'left', sink: 0 },
  // the lightning's tree over the brick yard
  'ra-split-tree': ON_SHADOW,
  // the fig the scene changes behind, and its leaves
  'ra-exit-fig': ON_SHADOW,
  'ra-exit-crown': animated(beats('ra-exit-crown', '00123321'), 14),
  'ra-pool': { sink: 7 },
  // what the rains left, let into the straw
  'ra-wash': animated(frames('ra-wash', 16), 8, { sink: 8 }),
  // the trunk under the rope bridge's far end, day on one side of it and lamplight on the other
  'ra-column': ON_SHADOW,
  // a cleft in the west rim's face and the monitor whose den it is, his tail down over the straw
  'ra-den': {},
  'ra-den-tail': animated(beats('ra-den-tail', '0000123321011232'), 13),
  // the crack in the roof under the road out, the dust in its light and the rock that came down with it
  'ra-day-crack': {},
  'ra-day-dust': animated(frames('ra-day-dust', 12), 10),
  'ra-day-sprout': {},
  'ra-day-heap': ON_SHADOW,
  'ra-candles': animated(frames('ra-candles', 3), 9, { sink: 2 }),
  'ra-brazier': animated(frames('ra-brazier', 4), 6, { sink: 2 }),
  'ra-slab-fall': ON_SHADOW,
  'ra-stone': ON_SHADOW,
  'ra-stones-low': ON_SHADOW,
  'ra-stones-wedge': ON_SHADOW,
  'ra-stones-flat': ON_SHADOW,
  'ra-shelter': ON_SHADOW,
  // its treads lie on the ground's own steps of 8, its poles on stones and in holes under them
  'ra-scaffold': { sink: 37 },
  ...Object.fromEntries([24, 32, 40].map(sand)),
  'ra-devil': animated(DEVIL, 7, ON_SHADOW),
  // its small animals, with none of the road's black lines in this light
  'ra-monitor': animated(beats('ra-monitor', '0001000100222322'), 30, { sink: 1 }),
  'ra-hare': animated(beats('ra-hare', '00000100011000'), 22, { sink: 1 }),
  'ra-snake': animated(beats('ra-snake', '00000100'), 26),
  'ra-ants': animated(frames('ra-ants', 4), 7, { sink: 5 }),
  'ra-wood': ON_SHADOW,
  ...swaying(['ra-grass', 'ra-grass-b'], '0011232332110', 9),
  ...swaying(['ra-grass-tall', 'ra-grass-dun'], '0001123321', 10),
  ...swaying(['ra-grass-fan'], '0112210', 12),
  'ra-thorn-sway': animated(beats('ra-thorn-sway', '00112232110'), 11, ON_SHADOW),
  ...swaying(['ra-thorn-low', 'ra-thorn-low-b'], '0112321100', 10),
};
