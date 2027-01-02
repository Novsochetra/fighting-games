import { designOf, dressOf } from './14-phnom-kulen-design.js';
import { dropIn } from '../ambushes.js';

const design = designOf(-296);
const { at, floors, blocks, backs, highWays, highSteps, standing, waters } = design;

const GROUND = [
  // the bank under the leaning tree, and down into the carved bed
  [0, 152],
  [64, 160],
  [128, 176],
  [160, 200],
  // out of it, up to the terrace before the stone bridge
  [304, 184],
  [336, 160],
  [368, 144],
  [400, 120],
  // the pool under the stone bridge
  [480, 184],
  [704, 168],
  [736, 152],
  // the fishers' yard
  [768, 136],
  // the pool under the fall, the log over it
  [880, 184],
  [992, 168],
  // the low way through the rock, and up to the cave's mouth
  [1120, 152],
  [1136, 144],
];

// the carved lotus in the bed
const LOTUS = [
  [222, 11, 164],
  [233, 57, 161],
  [290, 14, 164],
];

// the stone bridge: the ledges on its near leg, and along its back from edge to edge
const LEDGES = [
  [480, 34, 134],
  [478, 26, 104],
];
const ARCH = [
  [485, 12, 86],
  [497, 8, 82],
  [505, 171, 80],
  [676, 8, 86],
  [684, 12, 92],
];

// the stones in the pool under it
const STONES = [
  [578, 27, 165],
  [605, 62, 154],
  [667, 30, 159],
];

// the log over the last pool, and the boulder one climbs to it from
const LOG = [
  [884, 22, 127],
  [906, 10, 129],
  [916, 62, 131],
  [978, 13, 128],
];
const BOULDER = [[940, 42, 147]];

// over the rock with the low way through it
const ROOF = [
  [1024, 16, 112],
  [1040, 16, 96],
  [1056, 48, 88],
  [1104, 16, 104],
];

const DRESS = [
  ['reeds', 86, 162],
  ['shard', 402, 122],
  ['reeds-turned', 706, 170],
  ['reeds-low', 740, 154],
  ['fish-trap', 802, 138],
  ['net', 840, 138],
  ['reeds-low', 1000, 170],
  ['fern-stone-turned', 1090, 170],
  ['boulder-small', 1028, 170],
];

export const CARVED_RIVER = {
  label: 'Carved River',
  scene: 'river',
  sceneFrom: at(0),
  screens: 852 / 384,
  tiles: 'pk2-river',
  ground: floors({ to: 1152, row: 152 }, GROUND.slice(1)),
  blocks: blocks([
    [1024, 1040, 112, 128],
    [1040, 1056, 96, 128],
    [1056, 1104, 88, 128],
    [1104, 1120, 104, 128],
  ]),
  backs: backs([[1040, 1104, 128, 168]]),
  platforms: [
    ...highSteps([...LOTUS, ...ARCH, ...STONES, ...LOG]),
    ...highWays([...LEDGES, ...BOULDER, ...ROOF]),
  ],
  shallows: waters([
    [160, 304, 184],
    [480, 704, 168],
    [880, 992, 168],
  ]),
  crateAt: at(1070),
  breakables: [
    [at(352), 'basket'],
    [at(788), 'jar'],
  ],
  throwsDown: 124,
  waves: [
    { kinds: ['poler', 'diver', 'runner'], at: at(470), standing: [standing('sling', 630, 80)] },
    { ...dropIn(['hauler', 'diver', 'hauler']), at: at(640) },
    {
      kinds: ['oarsman', 'poler', 'diver', 'sling'],
      at: at(940),
      standing: [standing('roller', 1064, 88)],
    },
  ],
  dress: dressOf({ at, art: 'river' }, GROUND, DRESS),
};
