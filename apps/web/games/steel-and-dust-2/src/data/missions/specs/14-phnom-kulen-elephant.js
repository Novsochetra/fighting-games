import { dropIn } from '../ambushes.js';
import { designOf, dressOf } from './14-phnom-kulen-design.js';

const design = designOf(-296);
const { at, floors, blocks, backs, highWays, standing } = design;

const GROUND = [
  // off the lift, up to the first terrace, and the gallery under it
  [0, 168],
  [64, 160],
  [96, 144],
  [128, 128],
  [160, 184],
  [336, 168],
  // the elephant's court
  [368, 176],
  // the second terrace, and a step of it by the frangipani, or nobody gets up there again
  [656, 160],
  [688, 144],
  [720, 128],
  [816, 160],
  [832, 184],
  // the stairs past the tower, up to the crown
  [912, 168],
  [944, 152],
  [1088, 136],
  [1120, 120],
];

const GALLERY = [
  [160, 224, 104, 136],
  [224, 288, 104, 128],
  [288, 304, 112, 128],
];

const HIGH_WAYS = [
  [160, 128, 104],
  [288, 16, 112],
  // the pillar that is left of its wall: the way up onto it from the court
  [300, 23, 135],
];

const DRESS = [
  ['root-wall', 262, 186],
  ['fern', -6, 170],
  ['lion', 26, 170],
  ['basin', 176, 186],
  ['roof-tiles', 212, 186],
  ['bush', 370, 178],
  ['grass', 640, 178],
  ['stone-frog', 914, 170],
  ['lion-turned', 952, 154],
  ['fern-low', 1060, 154],
];

export const STONE_ELEPHANT = {
  label: 'The Stone Elephant',
  scene: 'elephant',
  sceneFrom: at(0),
  screens: 852 / 384,
  tiles: 'pk2-elephant',
  ground: floors({ to: 1152, row: 168 }, GROUND.slice(1)),
  blocks: blocks(GALLERY),
  backs: backs([
    [160, 224, 136, 184],
    [224, 288, 128, 184],
  ]),
  platforms: highWays(HIGH_WAYS),
  crateAt: at(1104),
  breakables: [
    [at(352), 'basket'],
    [at(798), 'jar'],
  ],
  throwsDown: 124,
  waves: [
    {
      kinds: ['jackal', 'shield', 'sawyer'],
      at: at(330),
      standing: [standing('sling', 262, 104)],
    },
    {
      kinds: ['gongman', 'assassin', 'jackal', 'bomber'],
      at: at(560),
      standing: [standing('sentry', 760, 128)],
    },
    {
      ...dropIn(['hauler', 'sawyer', 'assassin', 'hauler']),
      at: at(880),
      standing: [standing('sling', 1000, 152)],
    },
    {
      kinds: ['juggernaut', 'bomber', 'gongman', 'assassin'],
      at: at(1050),
      standing: [standing('sling', 1136, 120)],
    },
  ],
  dress: dressOf({ at, art: 'elephant' }, GROUND, DRESS),
};
