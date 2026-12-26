import { FIRST_TREE, GATE_TREE } from '../../gallop-scenery.js';

// [offset, piece, where] each, as placeDress in tile-layout.js reads them. The old landing
// (np_gallop_walk.py) and the turf bank before the raft (np_gallop_bank.py) lie over the tiles
export const GALLOP_DRESS = [
  [-15, 'gl-bank'],
  [FIRST_TREE.fromGallop, 'gl-first-tree', FIRST_TREE.up],
  [-311, 'gl-walk', -32],
  [1434, 'np-sunk-blocks', -33],
  [GATE_TREE, 'gl-gate-tree'],
  [GATE_TREE - 48, 'gl-gate-day', 39],
  [GATE_TREE - 84, 'egret-bolting', 129],
  [GATE_TREE + 50, 'egret-bolting', 109],
];
