import { layoutMission } from '../../src/data/missions/layout.js';
import { MISSIONS } from '../../src/data/missions/index.js';
import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { spawnRaiderAt } from '../../src/sim/stage/spawn-enemy.js';
import { floorBelow } from '../../src/sim/stage/terrain.js';
import { createTestGame, runTicks } from './test-game.js';

// where things are on the road, from the zone's left wall
export const SPAN = 232;
export const BREACH = [600, 680];
export const RUN = [832, 896, 960];
export const FENCE_AT = 440;

const RISE = 32;
const PIT = -16;

const SPEC = {
  name: 'Heap',
  theme: 'tonleSap',
  boss: 'guardian',
  lakeProps: 'bengMealea',
  entersDry: true,
  reinforcements: ['knife'],
  crates: [],
  props: [],
  endWall: 'angkorWatDoor',
  zones: [
    {
      screens: 3,
      throwsDown: 70,
      ground: [
        [-300, RISE],
        [200, RISE],
        [200, PIT],
        [264, PIT],
        [264, RISE],
        [800, RISE],
        [800, PIT],
        [976, PIT],
        [976, 8],
        [992, 8],
        [992, RISE],
        [1152, RISE],
      ],
      moats: [[...BREACH, 'pool']],
      fallingPlanks: [SPAN, ...RUN].map((middle) => [middle, RISE]),
      fences: [FENCE_AT],
      waves: [['knife']],
    },
    { boss: 'guardian' },
  ],
};

// a road of old spans over dry pits, a breach and a thorn fence, in Beng Mealea's props, laid over
// the game's first mission; `leave` puts that back
export function heapRoad() {
  const [first] = MISSIONS;
  MISSIONS[0] = layoutMission(SPEC, 0);
  const { left } = MISSIONS[0].zones[0];

  return {
    left,
    at: (offset) => left + offset,

    leave: () => {
      MISSIONS[0] = first;
    },
  };
}

// a hero at `x` with only the raiders put there ([kind, x]), every sound noted
export function heapGame({ x, raiders = [], io = {} }) {
  const sounds = [];
  const game = createTestGame({ io: { sfx: (key) => sounds.push(key), ...io } });
  selectMission(game, 0);
  startPlay(game);

  Object.assign(game, { gateRun: null, trees: [] });
  const [zone] = MISSIONS[0].zones;
  Object.assign(game.stage, { zoneIndex: 0, waveIndex: 0, spawnQueue: [] });
  game.arena = { left: zone.left, right: zone.right };
  game.camera.x = Math.max(zone.left, Math.min(x - 160, zone.right - 384));

  const y = floorBelow(game.terrain, x, -Infinity);
  Object.assign(game.player, { x, y, airborne: false, state: 'idle' });

  const placed = raiders.map(([kind, at]) =>
    spawnRaiderAt(game, kind, { x: at, y: floorBelow(game.terrain, at, -Infinity) }),
  );

  return { game, sounds, raiders: placed };
}

// no wave comes in on the watched fight, and the hero cannot fall
export function play(game, ticks, watch) {
  for (let i = 0; i < ticks; i++) {
    game.stage.spawnQueue = [];
    game.stage.reinforcementTimer = 0;
    game.player.hp = game.player.maxHp;
    runTicks(game, 1);
    if (watch?.(i) === true) {
      return i;
    }
  }

  return ticks;
}
