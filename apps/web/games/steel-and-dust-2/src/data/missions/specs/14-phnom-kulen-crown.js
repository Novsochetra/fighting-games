import { allPainted, designOf, dressOf } from './14-phnom-kulen-design.js';

const design = designOf(-296);
const { at, floors, painted, highWays, standing } = design;

const GROUND = [
  // over the crown's rim and down into its bowl, where the ship lies
  [0, 120],
  [64, 136],
  [96, 152],
  [192, 168],
  [224, 184],
  // up its far side to the shrine
  [896, 168],
  [928, 152],
  [976, 136],
  [1088, 120],
];

// two beams out of the wreck, each across a pair of stones
const BEAMS = [
  [319, 62, 172],
  [682, 62, 172],
];

const DRESS = [
  ['lamp', 20, 122],
  ['cable-stones', 226, 186],
  ['lamp-dark', 944, 154],
  ['lamp', 1110, 122],
];

// the last raiders are met before the ship's bow, and its hunter sleeps out of their sight, before its hatch. The
// screen goes on to him once they are down
const LAST_RAIDERS = at(340);
const HUNTERS_GROUND = at(512);
const HUNTER = at(776);

export const OPEN_CROWN = {
  label: 'The Open Crown',
  scene: 'crown',
  sceneFrom: at(0),
  // on past the last lamp, as far as the shrine on the rim stands
  screens: 956 / 384,
  tiles: 'pk2-crown',
  ground: floors({ to: 1264, row: 120 }, GROUND.slice(1)),
  hollows: painted([allPainted(1264)]),
  platforms: highWays(BEAMS),
  crateAt: at(416),
  breakables: [
    [at(177), 'jar'],
    [at(480), 'firewood'],
  ],
  waves: [
    {
      kinds: ['stoker', 'knife', 'juggernaut', 'assassin'],
      at: LAST_RAIDERS,
      lock: true,
      standing: [standing('sling', 350, 172)],
    },
  ],
  boss: 'prismHunter',
  bossWaitsAt: HUNTER,
  bossMetFrom: 0,
  bossLocksAt: HUNTERS_GROUND,
  roadGoesOn: true,
  dress: dressOf({ at, art: 'crown' }, GROUND, DRESS),
};
