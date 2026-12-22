import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { seededRandom } from '../../support/seeded-random.js';
import { stand } from '../../support/ride-game.js';
import { hop, riseAt, riseOf, routeGame, startAt, walkTo } from '../../support/route-walker.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const PHNOM_DA = MISSIONS.find((mission) => mission.theme === 'phnomDa');
const ZONE = PHNOM_DA.zones.findIndex((zone) => zone.scene === 'cave');
const CAVE = PHNOM_DA.zones[ZONE];

const block = (index) => index * 16 + 4;
const cave = () => routeGame('phnomDa', ZONE);

beforeEach(() => {
  Math.random = seededRandom(2105);
});
afterEach(() => {
  Math.random = originalRandom;
});

describe('the way through the Cave', () => {
  it('goes down from the landing and over the sump on the natural arch', () => {
    const { game, at } = cave();
    startAt(game, at(40));

    const jumps = [block(11), block(15)].map(at);
    const hero = walkTo(game, at(block(20)), { jumps });

    expect(riseOf(hero)).toBe(64);
  });

  it('goes on from the arch to the cell with one running jump', () => {
    const { game, at } = cave();
    startAt(game, at(block(19)), { onDeck: true });

    const hero = walkTo(game, at(block(27)), { jumps: [at(block(22) + 8)] });

    expect(riseOf(hero)).toBe(48);
  });

  it('or drops beside the arch, wades the sump under it and climbs out by its treads', () => {
    const { game, at } = cave();
    startAt(game, at(block(15)));

    const under = walkTo(game, at(block(20)));
    expect(riseOf(under)).toBe(0);

    const jumps = [block(21) + 8, block(22) + 8, block(23) + 8].map(at);
    const hero = walkTo(game, at(block(27)), { jumps });
    expect(riseOf(hero)).toBe(48);
  });

  it('dips through the squeeze under the low roof and climbs to the great chamber', () => {
    const { game, at } = cave();
    startAt(game, at(block(34)));

    const jumps = [block(41) + 4, block(42) + 4, block(45)].map(at);
    const hero = walkTo(game, at(block(50)), { jumps });

    expect(riseOf(hero)).toBe(64);
    expect(hero.hp).toBe(hero.maxHp);
  });

  it('climbs the rock, leaps the hole down to the sledge’s ledge and hops up to the hoist', () => {
    const { game, at } = cave();
    startAt(game, at(block(48)));

    const hero = walkTo(game, at(block(64)), {
      jumps: [at(block(49)), at(block(53) + 8), at(block(60))],
    });

    expect(riseOf(hero)).toBe(64);
    expect(hero.hp).toBe(hero.maxHp);
    expect(riseAt(game, at(block(71)))).toBeGreaterThan(64 + 40);
  });

  it('has a perch in the wall by the hoist that he can hop up to', () => {
    const { game, at } = cave();
    startAt(game, at(block(67)));

    const hero = hop(game, { to: at(block(69)) });

    expect(riseOf(hero)).toBe(112);
  });

  it('has a shelf at the chamber door, by the basin, a hop back from the high rock', () => {
    const { game, at } = cave();
    startAt(game, at(block(50) + 10));

    const hero = hop(game, { to: at(block(48)) });

    expect(riseOf(hero)).toBe(112);
  });

  it('never throws a running leap onto the high rock into the hole behind it', () => {
    for (const from of [0, 4, 8, 12]) {
      const { game, at } = cave();
      startAt(game, at(block(47)));

      const hero = walkTo(game, at(block(53)), { jumps: [at(block(49) + from)] });

      expect(riseOf(hero), `from ${from}`).toBe(80);
    }
  });
});

// near enough to strike or be struck; one who throws comes within the reach it throws from
const REACH = 72;
const reachOf = (kind) => (ENEMY_TYPES[kind].ranged ? ENEMY_TYPES[kind].range + 40 : REACH);

function caveGame() {
  const game = createTestGame();
  selectMission(game, PHNOM_DA.index);
  startPlay(game);
  game.gateRun = null;
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');

  return game;
}

function closestApproach(wave) {
  const game = caveGame();
  const { waves, left, right } = CAVE;
  Object.assign(game.stage, {
    zoneIndex: ZONE,
    waveIndex: waves.indexOf(wave) - 1,
    waveDelay: 0,
    spawnQueue: [],
    roadFrom: left,
  });
  game.arena = { left, right };
  // an earlier wave's raider still behind his cover would hold this one back: the hero beat him
  for (const cover of game.covers ?? []) {
    if (cover.x !== wave.cover) {
      cover.hider = null;
    }
  }

  stand(game, game.player, wave.at);
  game.camera.x = Math.max(left, Math.min(right - 384, wave.at - 160));

  const closest = new Map();
  for (let tick = 0; tick < 900; tick++) {
    Object.assign(game.player, { invincible: 99, hp: game.player.maxHp });
    runTicks(game, 1);
    for (const raider of game.fighters.filter((fighter) => fighter.side === 'enemy')) {
      const gap = Math.hypot(raider.x - game.player.x, raider.y - game.player.y);
      closest.set(raider, Math.min(closest.get(raider) ?? Infinity, gap));
    }
  }

  return [...closest.entries()].map(([raider, gap]) => ({ kind: raider.kind, gap }));
}

describe('the waves of the Cave', () => {
  it('holds each fight of the great chamber on a level floor of seven blocks or more', () => {
    const { game, at } = cave();
    const hoist = CAVE.waves.slice(2).map((wave) => wave.at);

    for (const hold of hoist) {
      const level = [0, 1, 2, 3, 4, 5, 6].map((step) => riseAt(game, hold + step * 16));

      expect(new Set(level)).toEqual(new Set([riseAt(game, at(block(62)))]));
    }
  });

  CAVE.waves.forEach((wave, waveIndex) => {
    it(`brings every raider of wave ${waveIndex + 1} to the hero, from where it enters`, () => {
      const approaches = closestApproach(wave);

      expect(approaches.length).toBeGreaterThanOrEqual(wave.kinds.length);
      for (const { kind, gap } of approaches) {
        expect(gap, kind).toBeLessThan(reachOf(kind));
      }
    });
  });
});
