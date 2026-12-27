import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { heroMoves } from '../../../src/data/styles/index.js';
import { SILENT_BLOSSOM } from '../../../src/data/ultimates/silent-blossom.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { equipWeapon } from '../../../src/sim/stage/flow.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import {
  BLOSSOM_CUTS,
  CUTS_AT,
  LAND_ALL_AT,
  PASS_AT,
  SETTLE_AT,
  STILL_AT,
} from '../../../src/sim/ultimates/blossom-timing.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createPlayingGame, runTicks, tap } from '../../support/test-game.js';

const { goneAt, cut, reckoning, end } = SILENT_BLOSSOM;
const originalRandom = Math.random;

function addRaider(game, offset, kind = 'grunt') {
  spawnEnemy(game, kind, 1);
  const raider = game.fighters.at(-1);
  Object.assign(raider, { entering: false, x: game.player.x + offset, hp: 400, maxHp: 400 });
  raider.ai.cooldown = 999;

  return raider;
}

function fight(offsets = [], kind = 'grunt') {
  const game = createPlayingGame({ settings: { hero: 'blossomronin' } });
  runTicks(game, 30);
  game.player.x += 60;
  game.player.facing = 1;

  return { game, raiders: offsets.map((offset) => addRaider(game, offset, kind)) };
}

const hurt = ({ hp, maxHp }) => maxHp - hp;
const onRoad = (game, { x, y }) => y >= groundAt(game.terrain, x) - 0.5;

function ultimate(offsets, kind) {
  const { game, raiders } = fight(offsets, kind);
  game.ultMeter = 100;
  tap(game, 'ult');

  return { game, raiders };
}

const runTo = (game, time) => {
  while (game.player.state === 'ult' && game.player.stateTime < time) {
    runTicks(game, 1);
  }
};

const burstOf = (game, name) => game.summons.find(({ sprite }) => sprite === name);

describe('Blossom Ronin', () => {
  beforeEach(() => {
    Math.random = seededRandom(17);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('reaches further than a Shade with a sword, on every blow of his light string', () => {
    const reach = (hero, id) => {
      const [x, , width] = heroMoves(hero, 'sword')[id].hitbox;

      return x + width;
    };
    for (const id of ['L1', 'L2', 'L3', 'L4', 'K1', 'K3', 'C2']) {
      expect(reach('blossomronin', id), id).toBeGreaterThan(reach('moss', id));
    }
  });

  it('keeps to his long sword: a weapon he is handed changes nothing', () => {
    const { game } = fight();
    equipWeapon(game, 'axe');
    expect(game.player.weapon).toEqual({ id: 'sword', durability: Infinity });
  });

  it('slides forward behind his moon cut and knocks them down', () => {
    const { game, raiders } = fight([50]);
    const from = game.player.x;
    startMove(game, game.player, 'S1');
    runTicks(game, 34);
    expect(game.player.x - from).toBeGreaterThan(15);
    expect(hurt(raiders[0])).toBeGreaterThanOrEqual(heroMoves('blossomronin', 'sword').S1.damage);
    expect(raiders[0].state).toBe('juggle');
  });

  it('swings the long sword round himself, hitting on both sides more than once', () => {
    const { game, raiders } = fight([30, -30]);
    startMove(game, game.player, 'S2');
    runTicks(game, 60);
    const { damage } = heroMoves('blossomronin', 'sword').S2;
    raiders.forEach((raider) => expect(hurt(raider)).toBeGreaterThan(damage * 2));
  });

  it('climbs with the raider he cuts up, from as far off as his blade is drawn', () => {
    const { game, raiders } = fight([30]);
    const from = game.player.y;
    startMove(game, game.player, 'S3');
    runTicks(game, 30);
    expect(game.player.y).toBeLessThan(from - 20);
    expect(raiders[0].y).toBeLessThan(from - 20);
  });

  it('dives out of the air on whoever is under his falling petal', () => {
    const { game, raiders } = fight([50]);
    Object.assign(game.player, { y: game.player.y - 50, airborne: true, state: 'air' });
    startMove(game, game.player, 'AS');
    runTicks(game, 40);
    expect(hurt(raiders[0])).toBeGreaterThanOrEqual(13);
  });

  it('is gone in a cloud of petals, then there again with his first cut', () => {
    const { game } = ultimate([60]);
    runTo(game, goneAt);
    expect(game.player.vanished).toBe(true);
    expect(burstOf(game, 'blossomroninGone')).toBeDefined();
    runTo(game, CUTS_AT - 1);
    expect(game.player.vanished).toBe(true);
    runTo(game, CUTS_AT);
    expect(game.player.vanished).toBe(false);
  });

  it('is on another side of them with each cut, and every cut lands', () => {
    const { game, raiders } = ultimate([60]);
    for (const { start, side } of BLOSSOM_CUTS) {
      runTo(game, start);
      expect(Math.sign(game.player.x - raiders[0].x), `at ${start}`).toBe(side);
    }

    expect(hurt(raiders[0])).toBe(BLOSSOM_CUTS.length * cut.damage);
  });

  it('shares his cuts among all of them and holds them off the road until he stands still', () => {
    const { game, raiders } = ultimate([60, 100, -40]);
    runTo(game, PASS_AT);
    raiders.forEach((raider) => expect(hurt(raider)).toBeGreaterThan(cut.damage * 3));
    runTo(game, STILL_AT);
    raiders.forEach((raider) => expect(onRoad(game, raider)).toBe(false));
  });

  it('keeps the screen still and himself on it while he is everywhere', () => {
    const { game } = ultimate([60, 100, -40]);
    runTo(game, goneAt);
    const { x } = game.camera;
    while (game.player.stateTime < LAND_ALL_AT - 1) {
      runTicks(game, 1);
      expect(game.camera.x).toBe(x);
      expect(game.player.x).toBeGreaterThanOrEqual(x);
      expect(game.player.x).toBeLessThanOrEqual(x + VIEW_WIDTH);
    }
  });

  it('stands still with the tree behind them all, then lands every cut at once', () => {
    const { game, raiders } = ultimate([60, 110]);
    runTo(game, STILL_AT);
    const tree = burstOf(game, 'blossomroninTree');
    const spots = raiders.map(({ x, y }) => [x, y]);
    const before = raiders.map(hurt);
    expect(tree.behind).toBe(true);
    runTo(game, LAND_ALL_AT - 1);
    expect(game.summons).toContain(tree);
    expect(raiders.map(({ x, y }) => [x, y])).toEqual(spots);
    expect(raiders.map(hurt)).toEqual(before);
    runTo(game, LAND_ALL_AT);
    expect(raiders.map(hurt)).toEqual(before.map((damage) => damage + reckoning.damage));
    expect(game.summons).not.toContain(tree);
  });

  it('lets nobody fall before every cut lands, then brings weak raiders down', () => {
    const { game, raiders } = ultimate([60, 110]);
    raiders.forEach((raider) => Object.assign(raider, { hp: 20 }));
    runTo(game, LAND_ALL_AT - 1);
    expect(raiders.map(({ hp }) => hp)).toEqual([1, 1]);
    runTo(game, LAND_ALL_AT + 2);
    expect(raiders.map(({ state }) => state)).toEqual(['ko', 'ko']);
  });

  it('leaves a boss standing on the road after it all', () => {
    const { game, raiders } = ultimate([60], 'juggernaut');
    runTo(game, SETTLE_AT);
    runTo(game, end + 5);
    runTicks(game, 120);
    expect(raiders[0].hp).toBeGreaterThan(0);
    expect(onRoad(game, raiders[0])).toBe(true);
    expect(raiders[0].state).not.toBe('down');
  });

  it('plays his ultimate out with nobody on the road, and ends on his feet in plain sight', () => {
    const { game } = ultimate([]);
    runTo(game, end + 5);
    expect(game.player.state).not.toBe('ult');
    expect(game.player.blowRush).toBeNull();
    expect(game.player.vanished).toBe(false);
    expect(onRoad(game, game.player)).toBe(true);
  });
});
