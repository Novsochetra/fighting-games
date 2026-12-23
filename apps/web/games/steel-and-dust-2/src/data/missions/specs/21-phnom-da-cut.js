import { HILL_BRIDGE } from './21-phnom-da-bridge.js';
import { CUT_DRESS } from './21-phnom-da-cut-dress.js';
import { CUT_EXIT } from './21-phnom-da-exits.js';
import { gridOf } from './21-phnom-da-grid.js';
import { surfaceIn } from '../ambushes.js';
import { archOf } from '../hollow-shapes.js';
import { hide } from './21-phnom-da-tells.js';

const { at, floors } = gridOf(0);

const spans = (rows) => rows.map(([from, to, ...rest]) => [at(from), at(to), ...rest]);

const FLOATS = [
  [30, 'cut-weed', { sink: 5 }],
  [146, 'float-boat', { bob: 1 }],
  [226, 'cut-turtle', { sink: 3 }],
  [530, 'cut-raft', { sink: 3 }],
  [852, 'float-log', { bob: 1 }],
  [898, 'cut-weed', { sink: 5 }],
];

export const LATERITE_CUT = {
  label: 'The Laterite Cut',
  scene: 'cut',
  screens: 3,
  tiles: 'pd-cut',
  ambience: { rain: 1, water: 0.3, thunder: 450, wind: 0.5, echo: 0.12, calls: { creak: 17 } },
  ground: floors({ from: 48, to: 1152 }, [
    [4, 64],
    [14, 80],
    [17, 40],
    [18, 0],
    [22, 24],
    [23, 48],
    [24, 80],
    [28, 48],
    [36, 80],
    [38, 56],
    [39, 48],
    [40, 40],
    [42, 32],
    [47, 64],
    [48, 72],
    [49, 64],
    [59, 16],
    [61, 48],
    [64, 32],
    [71, 112],
  ]),
  flood: { levels: [8, 12, 16, 26], rushes: [[at(18), at(23), 'left']], floats: FLOATS },
  gullies: HILL_BRIDGE.gullies,
  fallingPlanks: HILL_BRIDGE.fallingPlanks,
  hollows: [
    ...spans([
      [0, 1, 24],
      [1, 3, 32],
      [5, 6, 32],
      [6, 10, 48],
      [10, 11, 40],
      [12, 13, 40],
      [13, 15, 48],
      [15, 16, 40],
      [50, 54, 40],
      [55, 57, 40],
    ]),
    ...archOf(at(29), at(36), { spring: 16, crown: 32 }),
  ],
  blocks: spans([
    [39, 41, 112, 96],
    [41, 44, 112, 88],
    [44, 46, 112, 96],
  ]),
  platforms: [
    { at: at(10), width: 80, top: 112, kind: 'tile', depth: 16, bare: true },
    { at: at(18), width: 96, top: 64, kind: 'pdTrunk96', roof: true },
    { at: at(39), width: 112, top: 112, kind: 'tile', bare: true, roof: true },
    { at: at(46), width: 32, top: 64, kind: 'pdTrestle32' },
    // the raiders' planks over the trench, their far end on the roped stack: the upper way
    { at: at(59), width: 96, top: 96, kind: 'tile', bare: true, roof: true },
  ],
  dress: CUT_DRESS,
  covers: [
    // the raider's tell stands on the block of the top course
    [at(7), 'cut-blocks', { width: 64, height: 56, tuft: [-5, 0] }],
    [507, 'cut-cart', { width: 50, height: 26 }],
    [at(62) + 16, 'cut-stack', { width: 32, height: 48 }],
  ],
  breakables: [
    [206, 'trough', 'top'],
    [273, 'crate'],
    [676, 'toolRack', 'top'],
    [654, 'crate'],
    [752, 'wedges', 'top'],
    [878, 'charcoal'],
  ],
  waves: [
    { ...hide(['scrapper', 'knife', 'sling'], at(7)), at: at(8) },
    {
      ...surfaceIn(['diver', 'poler', 'knife', 'bomber'], [at(30) + 8, at(34)]),
      at: at(32),
    },
    {
      ...hide(['assassin', 'oarsman', 'scrapper', 'sling'], at(62) + 16),
      at: at(58) + 8,
      from: 'left',
    },
  ],
  exit: CUT_EXIT,
};
