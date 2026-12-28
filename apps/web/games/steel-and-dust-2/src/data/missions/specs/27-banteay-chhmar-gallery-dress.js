import { gridOf } from './27-banteay-chhmar-grid.js';

const { at } = gridOf(0);

// the lights in the openings under the plinth stand on the sills of the wall's picture, so many
// pixels under the ground over them

const VAULT = [
  [at(-2), 'zg-heap-drum'],
  [at(3), 'ec-tuft-b'],
  [at(7), 'zg-oil-lamp', -32],
  [at(8) + 4, 'ec-tuft'],
  [218, 'zg-oil-lamp', -32],
  [236, 'zg-vigil-few'],
  [324, 'zg-fern'],
];

const HEAP = [
  [356, 'zg-heap-right'],
  [462, 'zg-heap-tall'],
  [368, 'zg-vigil-few', -64],
  [420, 'zg-vigil-few', -80],
  [458, 'zg-roots', -90],
  [478, 'zg-heap-little'],
];

const WORKS = [
  [551, 'zg-lantern', 14],
  [538, 'zg-jar'],
  [598, 'zg-bench'],
  [618, 'zg-mallet'],
  [578, 'ec-chips'],
  [566, 'zg-rollers', 'top'],
  [602, 'zg-rope', 'top'],
  [762, 'zg-crane', 28],
  [768, 'zg-spout', 7],
  [866, 'zg-coals'],
];

const PANEL = [
  [1024, 'zg-frame'],
  [980, 'zg-lotus-bowl'],
  [998, 'zg-vigil-few'],
  [1052, 'zg-vigil-few'],
  [1072, 'zg-marigold-pot'],
  [952, 'zg-vigil', -32],
  [1024, 'zg-vigil-wide', -32],
  [1096, 'zg-vigil', -40],
  [1192, 'zg-winch'],
  [1262, 'zg-lamp-post'],
];

const STAIR = [
  [1286, 'zg-tea'],
  [1336, 'zg-roots-slim', -66],
  [1328, 'zg-fern'],
  [1392, 'ec-tuft'],
  [1514, 'zg-fern'],
  [1384, 'zg-fern-low'],
];

// `[offset, piece, where]` each: every piece is one of data/backdrops/banteay-chhmar-dress*.js
export const GALLERY_DRESS = [...VAULT, ...HEAP, ...WORKS, ...PANEL, ...STAIR];
