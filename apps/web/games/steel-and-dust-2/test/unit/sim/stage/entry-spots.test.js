import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../../src/config.js';
import { ENEMY_TYPES } from '../../../../src/data/enemies/enemy-types.js';
import { FENCE } from '../../../../src/data/lake-hazards.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { entrySpot, wayIn } from '../../../../src/sim/stage/entry-spots.js';
import { spawnEnemy } from '../../../../src/sim/stage/spawn-enemy.js';
import { waterAt } from '../../../../src/sim/stage/terrain.js';
import { FENCE_AT, heapGame, heapRoad } from '../../../support/heap-road.js';
import { createLootGame } from '../../../support/loot-game.js';
import { buildTerrain, useTerrain } from '../../../support/terrain-game.js';
import { runTicks } from '../../../support/test-game.js';

const VIEW = 384;
const KNIFE = ENEMY_TYPES.knife;
const VAULTER = ENEMY_TYPES.vaulter;
const DRY = MISSIONS.findIndex(({ entersDry }) => entersDry);

// two breaches a screen apart, `bridge` over the far one
const NEAR = [340, 420];
const FAR = [724, 780];
const BRIDGE = { at: 720, width: 64, rise: 0, kind: 'planks', solid: true };

function screenOver({ far = FAR, bridge = false }) {
  const { game } = createLootGame();
  useTerrain(game, buildTerrain({ moats: [NEAR, far], platforms: bridge ? [BRIDGE] : [] }));
  Object.assign(game, { arena: null, camera: { ...game.camera, x: 350 } });

  return game;
}

describe('a raider due in with water at both edges of the screen', () => {
  it('starts on a bank beyond the water he can leap, never in it', () => {
    const game = screenOver({});

    for (const side of [-1, 1]) {
      const spot = entrySpot(game, side, KNIFE);

      expect(spot.side).toBe(1);
      expect(spot.x).toBeGreaterThanOrEqual(FAR[1] + 12);
      expect(waterAt(game.terrain, spot.x)).toBeNull();
    }
  });

  it('comes from the side he is due from when that is as good a way in', () => {
    expect(entrySpot(screenOver({ far: [724, 740] }), 1, KNIFE).side).toBe(1);
  });

  it('vaults from his own side what the others cannot leap', () => {
    const spot = entrySpot(screenOver({}), -1, VAULTER);

    expect(spot.side).toBe(-1);
    expect(spot.x).toBeLessThan(NEAR[0] - 2);
  });

  it('walks in over a bridge on his feet', () => {
    const game = screenOver({ far: [724, 820], bridge: true });
    const heights = new Set();
    game.terrain.platforms[0].width = 104;
    game.missionIndex = DRY;

    spawnEnemy(game, 'knife', 1);
    const raider = game.fighters.at(-1);
    for (let i = 0; i < 240; i++) {
      runTicks(game, 1);
      heights.add(raider.y);
    }

    expect(raider.state).not.toBe('ko');
    expect(raider.x).toBeLessThan(350 + VIEW);
    expect([...heights]).toEqual([GROUND_Y]);
  });
});

describe('the way in', () => {
  it('is looked for only on a road that asks for it', () => {
    const game = screenOver({});

    expect(wayIn(game, -1, KNIFE)).toEqual({ side: -1, x: 350 - 18, byBridge: false });
    game.missionIndex = DRY;
    expect(wayIn(game, -1, KNIFE).side).toBe(1);
  });
});

describe('a raider due in from beyond a thorn fence', () => {
  let road;

  beforeEach(() => {
    road = heapRoad();
  });

  afterEach(() => road.leave());

  const gameBeforeThorns = () => {
    const { game } = heapGame({ x: road.at(FENCE_AT - 60) });
    game.camera.x = road.at(FENCE_AT - 320);

    return game;
  };

  it('comes in from the side the hero is on while it stands', () => {
    const game = gameBeforeThorns();

    expect(entrySpot(game, 1, KNIFE).side).toBe(-1);
    expect(entrySpot(game, -1, KNIFE).side).toBe(-1);
  });

  it('comes in from there once it is broken', () => {
    const game = gameBeforeThorns();
    game.fences[0].hits = FENCE.hits;

    expect(entrySpot(game, 1, KNIFE).side).toBe(1);
  });
});
