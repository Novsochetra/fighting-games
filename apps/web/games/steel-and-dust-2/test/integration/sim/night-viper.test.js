import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { heroMoves } from '../../../src/data/styles/index.js';
import { NIGHT_OF_BLADES } from '../../../src/data/ultimates/night-of-blades.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { equipWeapon } from '../../../src/sim/stage/flow.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import {
  AIR_AT,
  BLAST_AT,
  HANG_AT,
  RUSH_BLOWS,
  SLAM_AT,
  STEP_AT,
  STORM_AT,
} from '../../../src/sim/ultimates/blades-timing.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createPlayingGame, runTicks, tap } from '../../support/test-game.js';

const originalRandom = Math.random;

function addRaider(game, offset, kind = 'grunt') {
  spawnEnemy(game, kind, 1);
  const raider = game.fighters.at(-1);
  Object.assign(raider, { entering: false, x: game.player.x + offset, hp: 400, maxHp: 400 });
  raider.ai.cooldown = 999;

  return raider;
}

function fight(offsets = [], kind = 'grunt') {
  const game = createPlayingGame({ settings: { hero: 'nightviper' } });
  runTicks(game, 30);
  game.player.x += 60;
  game.player.facing = 1;

  return { game, raiders: offsets.map((offset) => addRaider(game, offset, kind)) };
}

function ultimate(offsets, kind) {
  const { game, raiders } = fight(offsets, kind);
  game.ultMeter = 100;
  tap(game, 'ult');

  return { game, raiders };
}

const hurt = ({ hp, maxHp }) => maxHp - hp;
const onRoad = (game, { x, y }) => y >= groundAt(game.terrain, x) - 0.5;
const bursts = (game, name) => game.summons.filter(({ sprite }) => sprite === name);
const { blow, airBlows, airBlow, end } = NIGHT_OF_BLADES;

const runTo = (game, time) => {
  while (game.player.state === 'ult' && game.player.stateTime < time) {
    runTicks(game, 1);
  }
};

describe('Night Viper', () => {
  beforeEach(() => {
    Math.random = seededRandom(17);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('keeps to her two swords: a weapon she is handed changes nothing', () => {
    const { game } = fight();
    equipWeapon(game, 'axe');
    expect(game.player.weapon).toEqual({ id: 'sword', durability: Infinity });
  });

  it('flies down the road behind both swords, cuts more than once and knocks them down', () => {
    const { game, raiders } = fight([40]);
    const from = game.player.x;
    startMove(game, game.player, 'S1');
    runTicks(game, 40);
    const { damage } = heroMoves('nightviper', 'sword').S1;
    expect(game.player.x - from).toBeGreaterThan(30);
    expect(hurt(raiders[0])).toBeGreaterThan(damage);
    expect(raiders[0].state).toBe('juggle');
  });

  it('turns with her swords out, cutting on both sides more than once', () => {
    const { game, raiders } = fight([26, -26]);
    startMove(game, game.player, 'S2');
    runTicks(game, 60);
    const { damage } = heroMoves('nightviper', 'sword').S2;
    raiders.forEach((raider) => expect(hurt(raider)).toBeGreaterThan(damage * 2));
  });

  it('climbs with the raider she spins up', () => {
    const { game, raiders } = fight([14]);
    const from = game.player.y;
    startMove(game, game.player, 'S3');
    runTicks(game, 30);
    expect(game.player.y).toBeLessThan(from - 20);
    expect(raiders[0].y).toBeLessThan(from - 20);
  });

  it('drops out of the air behind both blades on whoever is under her', () => {
    const { game, raiders } = fight([50]);
    Object.assign(game.player, { y: game.player.y - 50, airborne: true, state: 'air' });
    startMove(game, game.player, 'AS');
    runTicks(game, 40);
    expect(hurt(raiders[0])).toBeGreaterThanOrEqual(12);
  });

  it('goes from raider to raider, her shadow cutting again from the other side', () => {
    const { game, raiders } = ultimate([60, 110, -50]);
    const places = new Set();
    for (const { strikeAt } of RUSH_BLOWS) {
      runTo(game, strikeAt);
      places.add(Math.round(game.player.x));
    }

    const twins = RUSH_BLOWS.filter(({ twin }) => twin).length;
    const cuts = raiders.reduce((sum, raider) => sum + hurt(raider), 0) / blow.damage;
    expect(places.size).toBeGreaterThan(3);
    expect(cuts).toBeGreaterThanOrEqual(RUSH_BLOWS.length + twins - 1);
  });

  it('cuts them in the air from both sides, then drops on them', () => {
    const { game, raiders } = ultimate([60]);
    runTo(game, AIR_AT - 1);
    const lifted = hurt(raiders[0]);
    runTo(game, HANG_AT - 1);
    expect(hurt(raiders[0]) - lifted).toBeGreaterThanOrEqual(airBlows.length * 2 * airBlow.damage);
    expect(onRoad(game, raiders[0])).toBe(false);
    expect(onRoad(game, game.player)).toBe(false);
    runTo(game, SLAM_AT + 1);
    expect(onRoad(game, game.player)).toBe(true);
  });

  it('holds them all in the middle of the storm, off the road, and is on every side of them', () => {
    const { game, raiders } = ultimate([60, 110, -50]);
    runTo(game, STORM_AT + 24);
    const sides = new Set();
    while (game.player.stateTime < STEP_AT - 1) {
      runTicks(game, 1);
      const middle = game.player.blowRush.middle.x;
      sides.add(Math.sign(game.player.x - middle));
      raiders.forEach((raider) => {
        expect(onRoad(game, raider)).toBe(false);
        expect(Math.abs(raider.x - middle)).toBeLessThan(60);
      });
    }

    expect([...sides].sort()).toEqual([-1, 1]);
  });

  it('keeps the storm painted until the great cross, and the screen still in it', () => {
    const { game } = ultimate([60, 110]);
    runTo(game, STORM_AT + 24);
    const { x } = game.camera;
    while (game.player.stateTime < BLAST_AT - 1) {
      runTicks(game, 1);
      expect(bursts(game, 'nightviperStorm').length, game.player.stateTime).toBeGreaterThan(0);
      expect(Math.abs(game.camera.x - x)).toBeLessThan(4);
    }

    runTo(game, BLAST_AT + 3);
    expect(bursts(game, 'nightviperBurst')).toHaveLength(1);
  });

  it('steps out of the storm onto the road, on the screen and facing it', () => {
    const { game } = ultimate([60, 110]);
    runTo(game, BLAST_AT - 1);
    const { x, facing, blowRush } = game.player;
    expect(onRoad(game, game.player)).toBe(true);
    expect(facing).toBe(Math.sign(blowRush.middle.x - x));
    expect(x).toBeGreaterThan(game.camera.x);
    expect(x).toBeLessThan(game.camera.x + VIEW_WIDTH);
  });

  it('lets nobody fall before the great cross, then brings weak raiders down', () => {
    const { game, raiders } = ultimate([60, 110]);
    raiders.forEach((raider) => Object.assign(raider, { hp: 20 }));
    runTo(game, BLAST_AT - 1);
    expect(raiders.map(({ hp }) => hp)).toEqual([1, 1]);
    runTo(game, BLAST_AT + 2);
    expect(raiders.map(({ state }) => state)).toEqual(['ko', 'ko']);
  });

  it('closes the storm round a boss, who stands on the road again after it all', () => {
    const { game, raiders } = ultimate([60], 'khan');
    runTo(game, STORM_AT + 1);
    expect(Math.abs(game.player.blowRush.middle.x - raiders[0].x)).toBeLessThan(40);
    runTo(game, end + 5);
    runTicks(game, 120);
    expect(raiders[0].hp).toBeGreaterThan(0);
    expect(onRoad(game, raiders[0])).toBe(true);
  });

  it('plays her ultimate out with nobody on the road, and ends on her feet', () => {
    const { game } = ultimate([]);
    runTo(game, end + 5);
    expect(game.player.state).not.toBe('ult');
    expect(game.player.blowRush).toBeNull();
    expect(onRoad(game, game.player)).toBe(true);
  });
});
