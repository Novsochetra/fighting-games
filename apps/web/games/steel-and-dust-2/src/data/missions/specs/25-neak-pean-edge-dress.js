import { FIRST_TREE } from '../../gallop-scenery.js';
import { gridOf } from './25-neak-pean-grid.js';

const { at } = gridOf(4);

// the door's side of the dyke, level under the title: the spirit house alone, and on a low bund behind
// the road the cart that has brought its jars this far
const LAND = [
  [-162, 'ed-spirit-house'],
  [-89, 'ed-bund', 'behind', -4],
  [-98, 'ox-cart-jars', 'behind', 14],
  [-20, 'hen'],
];

// the dyke's painted face, each picture from its left end, its foot on the screen's last row
const FACE = [
  [-300, 'ed-dyke-a', -32],
  [108, 'ed-dyke-b', -80],
  [at(28), 'ed-dyke-c', -48],
  [at(52), 'ed-dyke-d', -56],
];

const DYKE = [
  // a lamp at the stair's foot, out by day: the one that burns hangs in the culvert's dark
  [6, 'ed-lamp-post'],
  [at(1) + 10, 'egret-bolting'],
  // the bricks behind it in its light, their own pixels, so they lie where the face has them
  [195, 'ed-glow-lamp', -64],
  [194, 'ed-lamp-hung', -41],
  // the fishers' breakfast between the basket and the windlass, and the turf in its light
  [243, 'ed-hearth', 'behind', -1],
  [243, 'ed-hearth-glow', -14],
];

// the middle of the channel, between the sluice's two pillars
const GATE = at(24) + 8;

const SLUICE = [
  // what hauled its leaf up, on the dyke's top beside it
  [286, 'ed-winch', 'behind', -2],
  // the lake comes over the sill between the pillars
  [GATE, 'ed-weir', -6],
];

const CAMP = [
  // the very pixels of the bank painted under it, whose caves its roots hold
  [591, 'ed-great-tree', -14],
];

const POOLS = [
  // the water in the painted troughs and the sheets from one to the next, all one picture
  [750, 'ed-pools', -32],
];

const PAVILION = at(57) + 6;

const LANDING = [
  [PAVILION, 'ed-pavilion'],
  [at(59) + 6, 'hen'],
  [at(64) + 55, 'ed-jetty', -32],
  // half of both lies on the Gallop's side of the road, and is set there too (GALLOP_DRESS)
  [FIRST_TREE.fromEdge, 'gl-first-tree', FIRST_TREE.up],
  [1141, 'gl-walk', -32],
  [1151, 'frog'],
];

export const EDGE_DRESS = [...FACE, ...LAND, ...DYKE, ...SLUICE, ...CAMP, ...POOLS, ...LANDING];

// what lies on the lake before the road
export const EDGE_FLOATS = [[at(13) + 14, 'ed-buffalo', { sink: 5, bob: 1 }]];
