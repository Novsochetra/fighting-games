import { designOf, dressOf } from './14-phnom-kulen-design.js';

const { at, floors, blocks, roofs, backs, highWays, highSteps, standing, waters } = designOf(-296);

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

// the roof goes on up past the screen's top
const SKY = -32;
const upToTheSky = ([from, to, foot]) => [from, to, SKY, foot];
const OUT_OF_REACH = [
  [0, 64, 56],
  [512, 704, 24],
];
const OVERHEAD = [
  [64, 144, 40],
  [144, 432, 24],
  [432, 512, 40],
  [704, 800, 40],
  [800, 864, 24],
  [864, 960, 16],
  [960, 1024, 24],
  // on into the next zone's roof, or the sky shows between the two
  [1024, 1168, 40],
];
const TUNNEL = [
  [832, 864, 88, 104],
  [864, 976, 80, 104],
];
// its last stones, a little under the timber that is walked on there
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
  ['roots-long', 70, 96],
  ['drip-2', 92, 78],
  ['drip-3', 456, 80],
  ['drip-4', 520, 46],
  ['drip-1', 737, 138],
  ['drip-5', 830, 36],
  ['drip-4', 880, 38],
  ['drip-2-turned', 1024, 80],
  ['roots', 1000, 54],
  ['pale-fern', 40, 146],
  ['rubble', 110, 194],
  ['lamp', 372, 194],
  ['rope', 404, 194],
  ['pale-fern-low', 300, 194],
  ['pale-fern-tall', 752, 146],
  ['seam', 884, 162],
  ['frame', 832, 162],
  ['frame-turned', 929, 162],
  ['spire-3', 1034, 178],
  ['shelf-mushrooms', 1100, 178],
  ['drip-1', 590, 120],
  ['drip-3-turned', 640, 62],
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
  blocks: [
    ...blocks([...OUT_OF_REACH.map(upToTheSky), ...TUNNEL]),
    ...roofs([...OVERHEAD.map(upToTheSky), ...TUNNEL_END]),
  ],
  backs: backs([[848, 992, 104, 160]]),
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
