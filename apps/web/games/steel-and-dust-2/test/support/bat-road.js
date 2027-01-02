import { MISSIONS } from '../../src/data/missions/index.js';
import { layoutMission } from '../../src/data/missions/layout.js';
import { groundAt } from '../../src/sim/stage/terrain.js';
import { createRoadHazards } from '../../src/sim/hazards/road-hazards.js';

const LEVEL = [
  { kinds: ['knife', 'grunt', 'sling'], at: 140 },
  { kinds: ['knife', 'grunt', 'jackal'], at: 760 },
  { kinds: ['knife', 'shield', 'grunt'], at: 930 },
];

// a cave under the roost: a high bank from 300 on with a gap in it, a step of 8 at 700, a bowl, a
// torch and a lantern to shine; then a hall with none of it
export const BAT_SPEC = {
  name: 'Bat Lab',
  theme: 'phnomBanan',
  boss: 'khan',
  reinforcements: ['knife'],
  crates: ['ration'],
  props: [],
  endWall: 'banteaySreiDoor',
  zones: [
    {
      label: 'Roost',
      scene: 'deep',
      screens: 3,
      tiles: 'pb-deep',
      ground: [
        [-300, 0],
        [300, 0],
        [300, 32],
        [700, 32],
        [700, 40],
        [1152, 40],
      ],
      moats: [[480, 560, 'air']],
      waves: LEVEL,
      batStream: {
        first: 100,
        every: 600,
        lasts: 170,
        waves: [0, 1],
        lee: [[940, 980]],
        calls: [{ at: 1100, lasts: 120 }],
      },
      fires: [
        { x: 200, kind: 'bowl' },
        { x: 840, kind: 'torch' },
        { x: 640, kind: 'lantern', rise: 32, up: 70 },
      ],
      campfires: [420],
    },
    {
      label: 'Hall',
      scene: 'towers',
      screens: 2,
      tiles: 'pb-summit',
      ground: [
        [-300, 40],
        [768, 40],
      ],
      waves: LEVEL.slice(0, 1),
    },
  ],
};

// puts the road at the end of the mission list; the caller takes it off again (`MISSIONS.length`)
export function addBatRoad(change = {}) {
  const index = MISSIONS.length;
  const [roost, ...rest] = BAT_SPEC.zones;
  MISSIONS.push(layoutMission({ ...BAT_SPEC, zones: [{ ...roost, ...change }, ...rest] }, index));

  return index;
}

export function putOnBatRoad(game, change) {
  game.missionIndex = addBatRoad(change);
  const mission = MISSIONS[game.missionIndex];
  Object.assign(game, { terrain: mission.terrain, ...createRoadHazards(mission) });
  Object.assign(game.stage, { zoneIndex: 0, waveIndex: -1, spawnQueue: [] });

  return { mission, left: mission.zones[0].left };
}

export function standAt(game, fighter, x) {
  Object.assign(fighter, { x, y: groundAt(game.terrain, x), vx: 0, vy: 0, airborne: false });
  Object.assign(fighter, { entering: false, invincible: 0, state: 'idle' });

  return fighter;
}
