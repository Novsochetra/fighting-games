import { allPainted, designOf, dressOf } from './14-phnom-kulen-design.js';

const { at, floors, painted, ceilings, highWays, highSteps, standing, waters } = designOf(-296);

const GROUND = [
  // in at the mouth, and down to the foot of the stone tower
  [0, 144],
  [64, 160],
  [96, 176],
  [128, 192],
  // up to the plank bridge, and the pool under it
  [416, 176],
  [432, 160],
  [512, 200],
  [640, 184],
  [672, 160],
  [736, 144],
  // one more, to leap up onto the tunnel's roof from
  [784, 136],
  // the low tunnel, and out to the last window
  [832, 160],
  [1008, 168],
  [1040, 176],
  [1104, 168],
];

// how far up a head gets under the painted roof, a little into its dark folds, and in the tunnel
const SKY = -32;
const upToTheSky = ([from, to, foot]) => [from, to, SKY, foot];
const OVERHEAD = [
  [0, 64, 72],
  [64, 144, 46],
  [144, 432, 24],
  [432, 480, 34],
  [480, 512, 24],
  [512, 656, 18],
  [656, 768, 40],
  [768, 864, 32],
  [864, 976, 14],
  [976, 1024, 24],
  // on into the next zone's roof
  [1024, 1168, 44],
];
const TUNNEL_END = [[976, 1008, 96, 104]];

// the stone tower: its broad ledge, and over it the two of its upper floor with a fallen stone
// between them
const TOWER = [
  [155, 252, 134],
  [300, 95, 85],
  [168, 112, 76],
  [280, 7, 72],
  [287, 11, 68],
];

// along the planks, which sag a little to their middle
const PLANKS = [
  [486, 30, 144],
  [516, 156, 146],
  [672, 24, 144],
];

const TUNNEL_ROOF = [
  [832, 32, 88],
  [864, 112, 80],
  // its last timber, a little over the stone it lies on
  [976, 31, 90],
];

const DRESS = [
  ['pale-fern', 40, 146],
  ['rubble', 110, 194],
  ['lamp', 372, 194],
  ['rope', 404, 194],
  ['pale-fern-low', 300, 194],
  ['pale-fern-tall', 752, 146],
  ['frame', 832, 162],
  ['frame-turned', 929, 162],
  ['spire-3', 1034, 178],
  ['shelf-mushrooms', 1100, 178],
  ['pale-fern', 1120, 170],
];

// away from its windows the cave is dim: by its mouth, in the tunnel and before the way out
const dim = (from, to, [alpha, alphaTo]) => ({
  ...{ kind: 'wash', color: 'caveShade', blend: 'multiply' },
  ...{ from: at(from), to: at(to), alpha, alphaTo },
});
const LIGHTS = [
  dim(4, 44, [0, 0.34]),
  dim(44, 180, [0.34, 0]),
  dim(800, 912, [0, 0.3]),
  dim(912, 1024, [0.3, 0]),
  dim(1024, 1110, [0, 0.3]),
  dim(1110, 1168, [0.3, 0]),
];

export const BEHIND_THE_FALLS = {
  label: 'Behind the Falls',
  scene: 'cave',
  sceneFrom: at(0),
  screens: 852 / 384,
  tiles: 'pk2-cave',
  ground: floors({ to: 1152, row: 144 }, GROUND.slice(1)),
  hollows: painted([allPainted(1152)]),
  blocks: ceilings([...OVERHEAD.map(upToTheSky), ...TUNNEL_END]),
  platforms: [...highSteps([...TOWER, ...PLANKS]), ...highWays(TUNNEL_ROOF)],
  shallows: waters([[512, 640, 184]]),
  lights: LIGHTS,
  crateAt: at(352),
  breakables: [[at(216), 'jar']],
  throwsDown: 124,
  waves: [
    {
      kinds: ['hanger', 'sawyer', 'hanger'],
      at: at(340),
      standing: [standing('sling', 236, 76)],
    },
    { kinds: ['shield', 'assassin', 'smoker', 'sawyer'], at: at(600) },
    {
      kinds: ['hanger', 'crater', 'assassin', 'hanger'],
      at: at(900),
      standing: [standing('roller', 930, 80)],
    },
  ],
  dress: dressOf({ at, art: 'cave' }, GROUND, DRESS),
};
