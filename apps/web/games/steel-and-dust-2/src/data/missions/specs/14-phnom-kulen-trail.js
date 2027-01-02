import { designOf, dressOf } from './14-phnom-kulen-design.js';
import { BOUGHS, BRIDGE, HIGH_WAYS, ROCK } from './14-phnom-kulen-trail-ways.js';

const design = designOf(-300);
const { at, floors, blocks, backs, painted, highWays, highSteps, boards, standing } = design;

const GROUND = [
  // from the gate up to the lychee terrace
  [0, 160],
  [112, 152],
  [144, 144],
  [224, 160],
  [256, 176],
  // the hanging rock's own steps and its painted floor, where the raiders camp
  [272, 184],
  [282, 176],
  // up to the bridge's bank
  [560, 160],
  [592, 136],
  // a ledge for each foot of the root bridge, and the gully between them
  [656, 152],
  [704, 192],
  [784, 176],
  [816, 160],
  [832, 152],
  [896, 136],
  // the sunken way under the old rock
  [1024, 184],
  [1184, 168],
  [1200, 152],
  // the dip under the fallen trunk
  [1328, 184],
  [1376, 152],
  [1440, 168],
  // the pickers' yard, and up to the last terrace
  [1600, 152],
  [1632, 136],
  [1712, 144],
  [1776, 152],
];

// the camp's floor: the middle of the painted slab, which falls a little to the right
const CAMP = [
  [302, 162, 170],
  [464, 70, 172],
];

const PAINTED = [
  [272, 288, 184, 192],
  [288, 544, 176, 192],
];

const DRESS = [
  ['fern', 120, 154],
  ['fern-small', 250, 177],
  ['mushrooms', 1352, 185],
  ['fern-low', 290, 193],
  ['fern-small-turned', 530, 193],
  ['marker', 1680, 138],
  ['fern', 724, 194],
  ['mushrooms', 716, 193],
  ['creeper', 692, 189],
  ['basket-empty', 1462, 170],
  ['jar', 1532, 170],
  ['fern', 1700, 146],
  ['fern-small', 1300, 153],
  ['bush', 988, 138],
  ['bush-turned', 1136, 186],
  ['creeper-long', 1060, 166],
  ['creeper', 1154, 160],
];

export const LYCHEE_TRAIL = {
  label: 'Lychee Trail',
  scene: 'trail',
  screens: 4,
  tiles: 'pk2-trail',
  ground: floors({ to: 1840, row: 160 }, GROUND),
  hollows: painted(PAINTED),
  blocks: blocks([
    [1056, 1136, 96, 136],
    [1136, 1168, 104, 128],
  ]),
  backs: backs([
    [1072, 1136, 136, 184],
    [1136, 1152, 128, 184],
  ]),
  platforms: [
    ...boards(CAMP),
    ...highSteps([...BOUGHS, ...ROCK, ...BRIDGE]),
    ...highWays(HIGH_WAYS),
  ],
  crateAt: at(950),
  breakables: [
    [at(206), 'basket'],
    [at(774), 'crate'],
    [at(1100), 'basket'],
    [at(1572), 'basket'],
  ],
  throwsDown: 124,
  waves: [
    { kinds: ['sawyer', 'runner'], at: at(306), standing: [standing('sling', 234, 88)] },
    { kinds: ['crater', 'sawyer'], at: at(500), standing: [standing('roller', 470, 62)] },
    { kinds: ['macaque', 'hauler', 'macaque', 'sling'], at: at(780) },
    {
      kinds: ['runner', 'hauler', 'runner'],
      at: at(1104),
      standing: [standing('roller', 1240, 107)],
    },
    {
      kinds: ['crater', 'sawyer', 'hauler', 'macaque'],
      at: at(1480),
      standing: [standing('sling', 1500, 121)],
    },
  ],
  dress: dressOf({ at, art: 'trail' }, GROUND, DRESS),
};
