import { FOREST_CAMP } from './22-sambor-prei-kuk-forest-camp.js';
import { FOREST_GROUND } from './22-sambor-prei-kuk-forest-ground.js';

// the deck over the dry creek, and the one over the raiders' tunnel, as heights over the floor under
// them, for what stands on a deck that a higher one overhangs
const OVER_CREEK = 80;
const OVER_TUNNEL = 64;

// the way in from the door: a great tree, its roots over a bank of boulders with the resin tappers'
// lamp on a ledge of it and their jar slung from a root, a fallen trunk, a hoopoe on a stone, dry grass,
// and the knoll where the spirit house stands in the sun, dark leaves behind its candles
const WAY_IN = [
  [-162, 'tree-tall-a', 'behind'],
  [-92, 'fo-rise', 'behind', -2],
  [22, 'tree-tall-c', 'behind'],
  [70, 'fo-bamboo', 'behind'],
  [-150, 'hang-creep', 'sky'],
  [52, 'hang-creep', 'sky'],
  [-276, 'fo-grass-tall'],
  [-226, 'fo-stone'],
  [-208, 'fo-grass'],
  [-104, 'fo-tap-jar', 3],
  [-84, 'oil-lamp', 13],
  [-150, 'fo-stone-low'],
  [-62, 'fo-grass-low'],
  [-34, 'fo-fallen'],
  [8, 'fo-grass-tall'],
  [46, 'fo-stone'],
  [46, 'fo-hoopoe', 16],
  [64, 'fo-fern'],
  [92, 'fo-cycad'],
  [102, 'fo-bush-a'],
  [150, 'fo-bush-b'],
  [126, 'fo-spirit-house'],
  [166, 'of-incense'],
  [192, 'fall-dry-24', -22],
];

// under the upper path: a cool cave of roots where the resin tappers keep a lamp, a niche and water, and a
// monitor on the one stone the sun comes in to
const CREEK_CAVE = [
  [228, 'wall-root-c', 22],
  [302, 'wall-root-a', 26],
  [262, 'wall-crack-b', 0],
  [214, 'wall-fern-b', 16],
  [318, 'fo-niche', 10],
  [206, 'hang-root', 'hang'],
  [334, 'hang-root', 'hang'],
  [258, 'hang-root', 'hang'],
  [290, 'hang-creep', 'hang'],
  [276, 'fo-lantern-post'],
  [243, 'fo-monitor'],
  [288, 'fo-puddle', -3],
  [310, 'frog'],
];

// the upper path itself and the ox cart the first raiders hide behind, its shaft clear against the wood
const CREEK_DECK = [
  [204, 'fo-grass', OVER_CREEK],
  [200, 'fall-dry-32', 50],
  [336, 'fall-dry-48', 34],
  [290, 'fo-grass-low', OVER_CREEK],
  [330, 'fo-grass', OVER_CREEK],
];

// the great tree they burn for its resin, and the dead one at the bank's lip, the termites that ate it, the
// gully it will bridge under an old liana that weaver birds nest on, and a candle in a hollow of roots
// under its far bank
const DEAD_TREE = [
  [396, 'fo-resin-tree', 'behind'],
  [347, 'fo-stone-low'],
  [380, 'dove-off', 36],
  [404, 'fo-grass-tall'],
  [444, 'fo-chips'],
  [464, 'fall-dry-24', -22],
  [552, 'fo-liana', 'sky'],
  [552, 'fo-weavers', 'sky'],
  [520, 'fo-leaves-low'],
  [574, 'fo-fern'],
  [592, 'candle'],
  [590, 'fo-grass-low'],
  [606, 'fo-grass'],
  [618, 'squirrel-run'],
];

// the raiders' tunnel under the second deck, its pillars of earth, their lamps and brick loads
const TUNNEL = [
  [676, 'wall-root-a', 4],
  [788, 'wall-crack-a', 4],
  [650, 'hang-root', 'hang'],
  [724, 'hang-root', 'hang'],
  [668, 'te-bricks'],
  [676, 'di-hoes'],
  [728, 'fo-stubs'],
  [768, 'oil-lamp'],
  [789, 'fo-jamb', 'behind', -16],
  [796, 'fo-stone-low'],
  [548, 'ants'],
  [648, 'fall-dry-32', 34],
  [636, 'fo-snag', -1],
  [626, 'fo-bee-eater', 'top'],
  [656, 'fo-comb', 24],
  [656, 'fo-bees', 13],
];

const TUNNEL_DECK = [
  [652, 'fo-grass', OVER_TUNNEL],
  [671, 'brazier', 'top'],
  [694, 'rd-wood', 'top'],
  [716, 'fo-grass-low', OVER_TUNNEL],
  [766, 'fo-leaves-low', 'top'],
  [790, 'fo-grass', 'top'],
];

export const FOREST_DRESS = [
  ...FOREST_GROUND,
  ...WAY_IN,
  ...CREEK_CAVE,
  ...CREEK_DECK,
  ...DEAD_TREE,
  ...TUNNEL,
  ...TUNNEL_DECK,
  ...FOREST_CAMP,
];
