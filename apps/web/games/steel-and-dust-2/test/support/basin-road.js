import { withBasins } from '../../src/data/missions/basins.js';
import { MISSIONS } from '../../src/data/missions/index.js';
import { layoutMission } from '../../src/data/missions/layout.js';
import { gridOf } from '../../src/data/missions/specs/25-neak-pean-grid.js';
import { createFloods } from '../../src/sim/stage/create-floods.js';

const [weirs, locks] = [gridOf(4), gridOf(8)];

// terraces that run over into each other and at last into the lake, on both sides of a bank
const WEIRS = {
  label: 'Weirs',
  scene: 'causeway',
  screens: 3,
  tiles: 'np-causeway',
  ground: weirs.floors({ from: 0, to: 1152 }, [
    [5, 16],
    [9, 40],
    [19, 72],
    [23, 48],
    [32, 24],
    [38, -8],
    [42, 16],
    [48, 48],
  ]),
  moats: [
    [weirs.at(38), weirs.at(42), 'air'],
    [weirs.at(54), weirs.at(63), 'air'],
  ],
  platforms: [{ at: weirs.at(57), width: 48, top: 64, kind: 'tile', solid: true }],
  flood: {
    levels: [-12, -12, -12, -12],
    basins: [
      // it falls to the left, down two steps
      [weirs.at(5), weirs.at(9), 20],
      [weirs.at(9), weirs.at(19), 44, { glints: 'glints' }],
      // and here to the right, the last of them into the lake
      [weirs.at(23), weirs.at(32), 52],
      [weirs.at(32), weirs.at(38), 28],
      // a pool between two walls, a stage over its middle
      [weirs.at(54), weirs.at(63), 32],
    ],
  },
  waves: [
    { kinds: ['knife', 'sling'], at: 220 },
    { kinds: ['knife', 'prow'], at: 560 },
    { kinds: ['knife', 'poler'], at: 800 },
  ],
};

// one pool that fills, one that runs dry, and one that stays between two pedestals
const LOCKS = {
  label: 'Locks',
  scene: 'pools',
  screens: 3,
  tiles: 'np-pools',
  ground: locks.floors({ from: 48, to: 1152 }, [
    [9, 0],
    [24, 48],
    [33, 8],
    [44, 48],
  ]),
  moats: [
    [locks.at(52), locks.at(55), 'air'],
    [locks.at(57), locks.at(60), 'air'],
  ],
  platforms: [{ at: locks.at(15), width: 64, top: 48, kind: 'tile', roof: true }],
  flood: {
    look: 'pools',
    basins: [
      [locks.at(9), locks.at(24), [null, 36, 36, 36]],
      [locks.at(33), locks.at(44), [40, 40, null, null]],
      [locks.at(52), locks.at(60), 40],
    ],
  },
  waves: [
    { kinds: ['knife', 'sling'], at: 260 },
    { kinds: ['knife', 'prow'], at: 480 },
    { kinds: ['knife', 'poler'], at: 760 },
  ],
};

const COURT = {
  label: 'Court',
  scene: 'island',
  boss: 'khan',
  tiles: 'np-isle',
  ground: [
    [-300, 48],
    [384, 48],
  ],
  flood: { levels: [16, 16], look: 'island', glints: 'glints' },
};

export const BASIN_SPEC = {
  name: 'Basin Lab',
  theme: 'neakPean',
  boss: 'khan',
  reinforcements: ['knife'],
  crates: ['ration'],
  props: [],
  endWall: 'neakPeanDoor',
  zones: [WEIRS, LOCKS, COURT],
};

export function addBasinRoad() {
  const index = MISSIONS.length;
  MISSIONS.push(layoutMission(BASIN_SPEC, index));

  return index;
}

export function standingRoad(spec = BASIN_SPEC) {
  const mission = layoutMission(spec, 98);
  const floods = withBasins(mission, createFloods(mission));

  return { mission, floods, terrain: { ...mission.terrain, floods } };
}

export const placeOf = (mission, zone, block) =>
  mission.zones[zone].left + (zone ? locks : weirs).at(block);
