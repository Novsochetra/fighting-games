import { GATE_TREE } from '../../gallop-scenery.js';
import { POOLS_WAY_IN_DRESS } from './25-neak-pean-pools-dress.js';
import { CAUSEWAY_DAWN, CAUSEWAY_STONE, WEIR_HEAD } from './25-neak-pean-causeway-stone.js';
import { gridOf } from './25-neak-pean-grid.js';

const { at } = gridOf(12);

// a zone lays only what is on its own road, so the tree that stands across the border is laid by both
const FROM_THE_GALLOP = -1836;

// one thing to a screen that is looked at (the weir, the lookout on its pillar, the gate, the crane), and
// between two groups the paving lies bare. Turf hangs over two of its broken edges only, one where the quay ends and
// one where the raiders' begins
const LANDING = [
  [FROM_THE_GALLOP + GATE_TREE, 'gl-gate-tree'],
  [-102, 'cw-offering'],
  [-8, 'cw-slab', -5],
  // beside the stair and the slab, clear of the nest's tree
  [3, 'cw-gallery-post', 'behind', -2],
];

// the weir's paving is the road's line, and its foot, on row 213, lies under the lake; its water is the air's
const WEIR = [
  [124, 'cw-weir', -29 - WEIR_HEAD],
  [64, 'cw-joint-weir', -72],
];

const QUAY = [
  [299, 'cw-turf-right', -24],
  [308, 'mooring-post'],
  [308, 'cw-kingfisher', 26],
];

const STEPPING_PILLARS = [
  [at(22), 'cw-pier-low', 'behind', -9],
  [at(26) + 8, 'cw-pier-high', 'behind', -8],
  [398, 'cw-lotus', 'behind'],
];

const BOARDWALK = [
  // behind the deck and down into the lake beside one of its legs
  [736, 'cw-lamp-post', 'top', -58],
  [895, 'cw-turf-left', -24],
];

// the boat house under the quay with its lamp over the water, then the ferry and the far shore
const RAIDERS_QUAY = [
  [972, 'cw-crane'],
  [939, 'cw-boathouse', -80],
  [1017, 'cw-boat-lamp', -26],
  [915, 'cw-joint-boathouse', -88],
  [1100, 'cw-end-shore', -88],
  [1030, 'cw-shore-tree', -32],
  [1030, 'cw-shore-crown', 37],
];

export const CAUSEWAY_DRESS = [
  ...CAUSEWAY_STONE,
  ...LANDING,
  ...WEIR,
  ...QUAY,
  ...STEPPING_PILLARS,
  ...BOARDWALK,
  ...RAIDERS_QUAY,
  ...CAUSEWAY_DAWN,
  ...POOLS_WAY_IN_DRESS,
];
