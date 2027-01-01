import { MOAT_EXIT_DRESS } from './28-banteay-srei-dawn-exits.js';

// each piece's left edge from the zone's left wall, where its design in Pixelize has it (scene 9),
// and its foot over the ground under that edge; the deep's bed lies 48 under the road

const BACK = [
  MOAT_EXIT_DRESS,
  [896, 'moat-wall', 'behind', 6],
  [630, 'moat-hut', 'behind', -36],
  [-134, 'moat-tree', 'behind', -2],
  [946, 'moat-crane', 'behind', 68],
  [-16, 'moat-bridge-long', 'behind', -81],
  [252, 'moat-bridge-short', 'behind', 0],
];

const NEAR = [
  [-86, 'moat-basket', 'ground', -17],
  [438, 'moat-trap', 'ground', -1],
  [500, 'moat-trap-lying', 'ground', -1],
  [416, 'moat-turtle', 'ground', -1],
  [384, 'moat-mooring', 'ground', 32],
  [-147, 'moat-reeds-tall', 'ground', 36],
  [-36, 'moat-reeds-low', 'ground', -54],
  [624, 'moat-reeds-tall', 'ground', -38],
];

export const MOAT_DRESS = [...BACK, ...NEAR];
