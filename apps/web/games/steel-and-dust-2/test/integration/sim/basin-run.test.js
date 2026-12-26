import { afterAll, afterEach, beforeAll, describe, expect, it } from 'vitest';
import { createMemory, drive, keepAlive } from '../../../dev/tour/src/autopilot/drive.js';
import { seekTo } from '../../../dev/tour/src/timeline/seek.js';
import { SURFACE } from '../../../src/data/ambush.js';
import { FLOOD } from '../../../src/data/flood.js';
import { depthAt, surfaceAt } from '../../../src/data/missions/floods.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { fallFoot } from '../../../src/render/scene/ambient/falling-water.js';
import { lurkBy } from '../../../src/sim/hazards/lurkers.js';
import { startPlay } from '../../../src/sim/stage/flow.js';
import { floorBelow } from '../../../src/sim/stage/terrain.js';
import { standingEnemies } from '../../../src/sim/stage/zones.js';
import { tick } from '../../../src/sim/tick.js';
import { addBasinRoad, placeOf } from '../../support/basin-road.js';
import { createScenarioGame } from '../../support/game-driver.js';
import { seededRandom } from '../../support/seeded-random.js';

const random = Math.random;
let index;

beforeAll(() => {
  index = addBasinRoad();
});

afterEach(() => {
  Math.random = random;
});

afterAll(() => {
  MISSIONS.pop();
});

function start(seed = 1) {
  Math.random = seededRandom(seed);
  const game = createScenarioGame('moss', index);
  startPlay(game);

  return game;
}

const at = (zone, block) => placeOf(MISSIONS[index], zone, block);
const poolsOf = ({ terrain }) => terrain.floods.slice(-3);

function run(game, ticks, step = () => {}) {
  for (let i = 0; i < ticks; i++) {
    keepAlive(game);
    step(i);
    tick(game);
  }
}

function deepest(game) {
  const standing = game.fighters.filter(
    ({ state, airborne, entering }) => state !== 'ko' && !airborne && !entering,
  );

  return Math.max(
    0,
    ...standing.map(({ x, y }) => depthAt(game.terrain, x, floorBelow(game.terrain, x, y))),
  );
}

describe('a run up a road of basins', () => {
  it('is walked from end to end, nobody left standing out of his depth', () => {
    for (const seed of [1, 2]) {
      const game = start(seed);
      const memory = createMemory();
      let most = 0;
      for (let i = 0; i < 20000 && game.stage.zoneIndex < 2; i++) {
        keepAlive(game);
        drive(game, memory, { quickFights: true });
        tick(game);
        most = Math.max(most, deepest(game));
      }

      expect(game.stage.zoneIndex, `seed ${seed}`).toBe(2);
      expect(most, `seed ${seed}`).toBeLessThanOrEqual(FLOOD.wade);
    }
  });

  it('fills the empty pool once its raiders are beaten, and not before', () => {
    const game = start();
    seekTo(game, MISSIONS[index], at(1, 12));
    const [pool] = poolsOf(game);
    expect(pool.level).toBe(pool.bed);

    const memory = createMemory();
    let most = 0;
    for (let i = 0; i < 6000 && pool.level === pool.bed; i++) {
      most = Math.max(most, standingEnemies(game));
      keepAlive(game);
      drive(game, memory, { quickFights: true });
      tick(game);
    }

    expect(most).toBeGreaterThan(0);
    expect(standingEnemies(game)).toBe(0);
    run(game, 900, () => drive(game, memory, { quickFights: true }));
    expect(pool.level).toBe(pool.levels[1]);
  });
});

describe('a hero who drops into a full pool', () => {
  it('is out of his depth and set down on the wall beside it', () => {
    const game = start();
    seekTo(game, MISSIONS[index], at(1, 50));
    game.fighters = [game.player];
    Object.assign(game.player, { x: at(1, 53), y: 100, vy: 0, vx: 0, airborne: true });
    run(game, 200);
    expect(184 - game.player.y).toBe(48);
    expect(depthAt(game.terrain, game.player.x, game.player.y)).toBe(0);
  });
});

describe('a diver in a basin', () => {
  it('comes up out of its water in a clear splash, and lands on the wall beside it', () => {
    const game = start();
    seekTo(game, MISSIONS[index], at(1, 50));
    game.fighters = [game.player];
    expect(lurkBy(game, { kind: 'diver', spots: [at(1, 53)] })).toBe(true);
    expect(game.projectiles[0].y).toBe(144);

    const bursts = new Set();
    let landed = null;
    run(game, SURFACE.warn + 60, () => {
      game.summons.forEach(({ sprite }) => bursts.add(sprite));
      const diver = game.fighters.find(({ kind }) => kind === 'diver');
      landed ??= diver && !diver.airborne ? diver.y : null;
    });

    expect(bursts).toContain('jadeSplash');
    expect(184 - landed).toBe(48);
  });
});

describe('water that falls over a basin', () => {
  it('ends on the basin’s own water, and on the bed of a dry one', () => {
    const game = start();
    const foot = (zone, block) => fallFoot({ x: at(zone, block), fall: {} }, { game });
    expect([foot(0, 12), foot(1, 53)]).toEqual([140, 144]);
    expect(foot(1, 12)).toBe(184);
    expect(surfaceAt(game.terrain, at(0, 40))).toBe(196);
  });
});
