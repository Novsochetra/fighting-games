import { boatIn } from '../ambushes.js';
import { gridOf } from './27-banteay-chhmar-grid.js';
import { MOAT_DRESS } from './27-banteay-chhmar-moat-dress.js';

const { at, floors } = gridOf(12);

const LAKE = [at(6), at(65)];
const LAKE_LEVEL = -12;
const QUAY = 40;

export const THE_MOAT = {
  label: 'The Moat',
  scene: 'moat',
  screens: 3,
  tiles: 'bc-cause',
  materials: [[LAKE[1], at(90), 'bc-gallery']],
  ambience: { water: 0.45 },
  // a deck lies at the road's own height, so the quay's last step goes down to it
  ground: floors({ from: 8, to: 1152 }, [
    // up onto the landing, and down its last steps to the deck
    [-18, 24],
    [-17, QUAY],
    [1, 24],
    [2, 8],
    [3, 0],
    [67, 8],
    [69, 16],
  ]),
  platforms: [
    // its roof is over a jump up, so the blocks beside it are the step to it
    { at: at(-16), width: 64, top: QUAY + 38, kind: 'bcSunBlocks64' },
    { at: at(-12), width: 160, top: QUAY + 72, kind: 'bcQuayLanding160' },
  ],
  // the food waits on the quay before the landing
  crate: -222,
  crateLow: true,
  lake: LAKE,
  wash: 'jade',
  egrets: 240,
  flood: { levels: [LAKE_LEVEL, LAKE_LEVEL, LAKE_LEVEL], look: 'moat', glints: 'glints-pale' },
  boats: ['bcWarBoat'],
  raiderBoat: ['bcRaft', 'bcSkiff'],
  // the quiet between them is the drowned gate tower's
  waves: [
    // the second stone boat comes from ahead, its soldiers stepping down onto the deck
    {
      ...boatIn(['stonespear', 'stoneshield', 'stonespear'], 'bcSoldierBoat'),
      at: at(16),
      from: 'right',
    },
    // and past the drowned tower the raiders come from both sides
    { ...boatIn(['knife', 'sling', 'grunt', 'knife']), at: at(36) },
  ],
  dress: MOAT_DRESS,
};
