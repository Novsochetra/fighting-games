import { dropIn } from '../ambushes.js';
import { allPainted, designOf, dressOf } from './14-phnom-kulen-design.js';

const design = designOf(-296);
const { at, floors, painted, highWays, highSteps, standing } = design;

const GROUND = [
  // out of the cave, and up to the long ledge over the ravine
  [0, 168],
  [64, 160],
  [112, 152],
  // the low way under it, and out to the raiders' sacks
  [208, 192],
  [368, 176],
  [384, 160],
  [400, 152],
  // down to their timber stage
  [464, 168],
  [496, 184],
  // the low way under the cliff, and on to the lift
  [752, 168],
];

const LEDGE = [[204, 168, 150]];

// the boards of the stage, the lowest first, and the cliff one leaps to from the highest
const STAGE = [
  [546, 168, 144],
  [486, 146, 102],
  [556, 150, 58],
];
const CLIFF_TOP = [
  [740, 156, 88],
  [896, 16, 96],
];

const DRESS = [
  ['hanging-bush-small', 740, 146],
  ['crates', 216, 194],
  ['lantern-post', 262, 194],
  ['sacks', 412, 154],
  ['barrels', 700, 186],
  ['reel', 660, 186],
  ['winch', 548, 186],
];

export const GREAT_FALLS = {
  label: 'The Great Falls',
  scene: 'falls',
  sceneFrom: at(0),
  screens: 852 / 384,
  tiles: 'pk2-falls',
  ground: floors({ to: 1152, row: 168 }, GROUND.slice(1)),
  hollows: painted([allPainted(1152)]),
  platforms: [...highSteps(LEDGE), ...highWays([...STAGE, ...CLIFF_TOP])],
  crateAt: at(880),
  breakables: [
    [at(340), 'firewood'],
    [at(626), 'jar'],
  ],
  throwsDown: 124,
  waves: [
    {
      kinds: ['vaulter', 'bomber', 'shield'],
      at: at(330),
      standing: [standing('roller', 346, 150)],
    },
    {
      kinds: ['hauler', 'jackal', 'sentry', 'crater'],
      at: at(570),
      standing: [standing('sling', 520, 102), standing('bomber', 640, 58)],
    },
    {
      ...dropIn(['hanger', 'juggernaut', 'hanger', 'assassin']),
      at: at(830),
      standing: [standing('sling', 800, 88)],
    },
    { kinds: ['shield', 'bomber', 'vaulter', 'juggernaut'], at: at(1040) },
  ],
  dress: dressOf({ at, art: 'falls' }, GROUND, DRESS),
};
