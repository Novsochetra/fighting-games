import { MISSIONS } from '../../src/data/missions/index.js';
import { layoutMission } from '../../src/data/missions/layout.js';

// the floors of the Drowned Fields and the Stilt Village as direction.md has them, bare of their
// dressing, and a court for a boss
const FIELDS = {
  label: 'Drowned Fields',
  scene: 'fields',
  screens: 3,
  tiles: 'pd-fields',
  ground: [
    [-300, 0],
    [52, 0],
    [52, 16],
    [84, 16],
    [84, 32],
    [116, 32],
    [116, 48],
    [372, 48],
    [372, 56],
    [404, 56],
    [404, 64],
    [612, 64],
    [612, 8],
    [708, 8],
    [708, 32],
    [788, 32],
    [788, 48],
    [820, 48],
    [820, 64],
    [1152, 64],
  ],
  // every gap of a flooded zone is written open to the air: the flood itself is its water
  moats: [[308, 372, 'air']],
  platforms: [
    { at: 324, width: 32, top: 32, kind: 'tile', depth: 16 },
    { at: 612, width: 96, top: 64, kind: 'tile', depth: 16, solid: true },
  ],
  waves: [
    { kinds: ['knife', 'grunt', 'sling'], at: 140 },
    { kinds: ['knife', 'grunt', 'assassin'], at: 430 },
    { kinds: ['knife', 'shield', 'grunt'], at: 930 },
  ],
  flood: { levels: [-8, 12, 28, 54], floors: [48, 64, 64] },
  exit: { kind: 'lift', at: 1040, width: 96, ride: 300, arriveAt: 8, art: 'hoist' },
};

const VILLAGE = {
  label: 'Stilt Village',
  scene: 'fields',
  screens: 3,
  tiles: 'pd-fields',
  ground: [
    [-300, 32],
    [108, 32],
    [108, 48],
    [300, 48],
    [380, 48],
    [380, 64],
    [588, 64],
    [588, 32],
    [620, 32],
    [700, 32],
    [764, 32],
    [764, 48],
    [780, 48],
    [780, 64],
    [972, 64],
    [972, 48],
    [1152, 48],
  ],
  moats: [
    [300, 380, 'air'],
    [620, 700, 'air'],
  ],
  platforms: [
    { at: 324, width: 32, top: 40, kind: 'tile', depth: 16, solid: true },
    // a raft on the flooded yard, which goes under a while after it is stood on
    { at: 644, width: 32, top: -4, floats: 8, sinks: 45, kind: 'pdBambooRaft' },
  ],
  waves: [
    { kinds: ['knife', 'grunt', 'sling'], at: 140 },
    { kinds: ['knife', 'grunt', 'assassin'], at: 400 },
    { kinds: ['knife', 'shield', 'grunt'], at: 930 },
  ],
  flood: { levels: [-12, 8, 24, 38], floors: [48, 64, 64] },
  exit: { kind: 'lift', at: 1040, width: 96, ride: 300, arriveAt: 8, art: 'hoist' },
};

const COURT = {
  label: 'Court',
  scene: 'court',
  boss: 'khan',
  tiles: 'pd-court',
  ground: [
    [-300, 48],
    [384, 48],
  ],
  flood: { levels: [44, 38], floors: [48], turned: 52 },
};

export const FLOOD_SPEC = {
  name: 'Flood Lab',
  theme: 'phnomDa',
  boss: 'khan',
  reinforcements: ['knife'],
  crates: ['ration'],
  props: [],
  endWall: 'banteaySreiDoor',
  zones: [FIELDS, VILLAGE, COURT],
};

export function addFloodRoad() {
  const index = MISSIONS.length;
  MISSIONS.push(layoutMission(FLOOD_SPEC, index));

  return index;
}
