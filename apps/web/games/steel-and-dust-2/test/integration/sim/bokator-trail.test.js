import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { FIGHT_TRAILS } from '../../../src/data/fight-trails/index.js';
import { HEROES } from '../../../src/data/heroes.js';
import { heroMoves } from '../../../src/data/styles/index.js';
import { dash, startMove } from '../../../src/sim/fighters/actions.js';
import { moveTrailOf } from '../../../src/sim/fighters/move-trail.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { seededRandom } from '../../support/seeded-random.js';
import { snapshotGame } from '../../support/snapshot.js';
import { createPlayingGame, press, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const { bokator: TRAIL } = FIGHT_TRAILS;
const moves = Object.values(heroMoves('bokator', 'fists')).map((move) => [
  move.id,
  moveTrailOf(TRAIL, move),
]);
const isAerial = (id) => id.startsWith('A');

function fightAs(hero, { facing = 1, airborne = false, gap } = {}) {
  const game = createPlayingGame({ settings: { hero } });
  runTicks(game, 30);
  const { player } = game;
  player.x += 120;
  player.facing = facing;
  if (airborne) {
    Object.assign(player, { airborne: true, state: 'air', y: player.y - 90, vy: 0 });
  }

  if (gap) {
    spawnEnemy(game, 'grunt', facing);
    const raider = game.fighters.at(-1);
    Object.assign(raider, { entering: false, x: player.x + facing * gap, y: player.y, hp: 500 });
    raider.ai.cooldown = 999;
  }

  return game;
}

function trailOver(game, ticks) {
  const seen = { sweeps: new Set(), shadows: new Set(), bursts: new Set() };
  for (let i = 0; i < ticks; i++) {
    runTicks(game, 1);
    game.player.sweeps.forEach((sweep) => seen.sweeps.add(sweep));
    game.player.afterimages.forEach((image) => seen.shadows.add(image));
    game.player.blowBursts.forEach((burst) => seen.bursts.add(burst));
  }

  return seen;
}

function play(id, options) {
  const game = fightAs('bokator', { airborne: isAerial(id), ...options });
  startMove(game, game.player, id);

  return { game, ...trailOver(game, 50) };
}

describe('the gold Bokator leaves', () => {
  beforeEach(() => {
    Math.random = seededRandom(31);
  });
  afterEach(() => {
    Math.random = originalRandom;
    FIGHT_TRAILS.bokator = TRAIL;
  });

  it.each(moves)('is there in %s, and gone after it', (id, { sweep, shadows }) => {
    const { game, ...seen } = play(id);
    expect(seen.sweeps.size > 0).toBe(Boolean(sweep));
    expect(seen.shadows.size > 0).toBe(Boolean(shadows));
    expect([...seen.shadows].every((image) => image.statue)).toBe(true);
    runTicks(game, 40);
    expect(game.player.sweeps).toEqual([]);
    expect(game.player.afterimages).toEqual([]);
  });

  it.each([1, -1])('is ahead of him as the blow strikes, facing %i', (facing) => {
    const game = fightAs('bokator', { facing });
    const { player } = game;
    startMove(game, player, 'K1');
    runTicks(game, player.move.startup + 1);
    const [sweep] = player.sweeps;
    expect(player.hitboxActive).toBe(true);
    expect(sweep.x).toBe(player.x + facing * TRAIL.strips.head_kick.sweep.ahead);
    expect(sweep).toMatchObject({ facing, sprite: 'bokatorSweep' });
  });

  it('swings again and again in a spin, and never more than a few at once', () => {
    const game = fightAs('bokator');
    startMove(game, game.player, 'K2');
    let most = 0;
    const seen = new Set();
    for (let i = 0; i < 40; i++) {
      runTicks(game, 1);
      most = Math.max(most, game.player.sweeps.length);
      game.player.sweeps.forEach((sweep) => seen.add(sweep));
    }

    expect(seen.size).toBeGreaterThan(1);
    expect(most).toBeLessThanOrEqual(3);
  });

  it('bursts where the blow lands, and flies on while he stands in its hitstop', () => {
    const game = fightAs('bokator', { gap: 20 });
    const { player } = game;
    startMove(game, player, 'S1');
    for (let i = 0; i < 30 && !player.blowBursts.length; i++) {
      runTicks(game, 1);
    }

    const [{ born, facing }] = player.blowBursts;
    expect(facing).toBe(1);
    expect(player.hitstop).toBeGreaterThan(0);
    runTicks(game, 1);
    expect(game.tickCount).toBeGreaterThan(born);
  });

  it.each([false, true])('follows his dash, in the air: %s', (airborne) => {
    const game = fightAs('bokator', { airborne });
    dash(game, game.player, 1);
    const { shadows } = trailOver(game, 17);
    expect(shadows.size).toBeGreaterThan(1);
    expect([...shadows].every((image) => image.statue)).toBe(true);
  });

  // the recorded fights hold only if a trail is drawn and nothing more. He runs on after it, as the
  // dust of his strides is timed by when his animation started and draws from Math.random
  it.each([...moves.map(([id]) => id), 'dash'])('changes nothing in the fight of %s', (id) => {
    const fight = () => {
      Math.random = seededRandom(31);
      const game = fightAs('bokator', { airborne: isAerial(id), gap: 20 });
      const start = id === 'dash' ? dash : startMove;
      start(game, game.player, id === 'dash' ? 1 : id);
      press(game, 'right');
      const seen = [];
      for (let i = 0; i < 160; i++) {
        runTicks(game, 1);
        seen.push(snapshotGame(game));
      }

      return seen;
    };
    const withTrail = fight();
    delete FIGHT_TRAILS.bokator;
    expect(fight()).toEqual(withTrail);
  });

  it.each(HEROES.map(({ id }) => id).filter((id) => !FIGHT_TRAILS[id]))(
    'is not left by %s',
    (hero) => {
      const game = fightAs(hero, { gap: 20 });
      startMove(game, game.player, 'L5');
      const seen = trailOver(game, 40);
      expect(seen.sweeps.size + seen.bursts.size).toBe(0);
      expect([...seen.shadows].some((image) => image.statue)).toBe(false);
    },
  );
});
