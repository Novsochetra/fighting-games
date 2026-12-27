import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { heroMoves } from '../../../src/data/styles/index.js';
import { BLUE_CYCLONE } from '../../../src/data/ultimates/blue-cyclone.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { equipWeapon } from '../../../src/sim/stage/flow.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import {
  AIR_AT,
  BACK_AT,
  BLAST_AT,
  CATCH_AT,
  CYCLONE_AT,
  CYCLONE_BLOWS,
  FLY_AT,
  HANG_AT,
  RISE_AT,
} from '../../../src/sim/ultimates/cyclone-timing.js';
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
  const game = createPlayingGame({ settings: { hero: 'bluetiger' } });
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

const thrownIn = (game) => game.summons.find(({ sprite }) => sprite === 'bluetigerThrown');

const runTo = (game, time) => {
  while (game.player.state === 'ult' && game.player.stateTime < time) {
    runTicks(game, 1);
  }
};

describe('Blue Tiger', () => {
  beforeEach(() => {
    Math.random = seededRandom(17);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('lets his chain out: his long blows reach at least twice as far as his short ones', () => {
    const reach = (id) => {
      const [x, , width] = heroMoves('bluetiger', 'fists')[id].hitbox;

      return x + width;
    };
    for (const id of ['L4', 'C1', 'K3', 'S1']) {
      expect(reach(id), id).toBeGreaterThan(reach('L1') * 2);
    }
  });

  it('keeps to his nunchaku: a weapon he is handed changes nothing', () => {
    const { game } = fight();
    equipWeapon(game, 'axe');
    expect(game.player.weapon).toEqual({ id: 'fists', durability: Infinity });
  });

  it('flies at them behind his burning kick, hits more than once and knocks them down', () => {
    const { game, raiders } = fight([70]);
    const from = game.player.x;
    startMove(game, game.player, 'S1');
    runTicks(game, 34);
    const { damage } = heroMoves('bluetiger', 'fists').S1;
    expect(game.player.x - from).toBeGreaterThan(20);
    expect(hurt(raiders[0])).toBeGreaterThan(damage);
    expect(raiders[0].state).toBe('juggle');
  });

  it('whirls the chain round himself, hitting on both sides more than once', () => {
    const { game, raiders } = fight([26, -26]);
    startMove(game, game.player, 'S2');
    runTicks(game, 60);
    const { damage } = heroMoves('bluetiger', 'fists').S2;
    raiders.forEach((raider) => expect(hurt(raider)).toBeGreaterThan(damage * 2));
  });

  it('climbs with the raider he claws up', () => {
    const { game, raiders } = fight([14]);
    const from = game.player.y;
    startMove(game, game.player, 'S3');
    runTicks(game, 30);
    expect(game.player.y).toBeLessThan(from - 20);
    expect(raiders[0].y).toBeLessThan(from - 20);
  });

  it('drops out of the air on whoever is under his comet kick', () => {
    const { game, raiders } = fight([50]);
    Object.assign(game.player, { y: game.player.y - 50, airborne: true, state: 'air' });
    startMove(game, game.player, 'AS');
    runTicks(game, 40);
    expect(hurt(raiders[0])).toBeGreaterThanOrEqual(12);
  });

  it('throws his nunchaku through them all and stands where he is until it is back', () => {
    const { game, raiders } = ultimate([60, 110]);
    const { x } = game.player;
    runTo(game, BACK_AT - 1);
    expect(raiders.map(hurt)).toEqual([BLUE_CYCLONE.fling.damage, BLUE_CYCLONE.fling.damage]);
    expect(thrownIn(game).x).toBeGreaterThan(raiders[1].x - BLUE_CYCLONE.thrown.radius);
    runTo(game, CATCH_AT - 1);
    raiders.forEach((raider) => expect(hurt(raider)).toBeGreaterThan(BLUE_CYCLONE.fling.damage));
    expect(Math.abs(thrownIn(game).x - x)).toBeLessThan(BLUE_CYCLONE.thrown.hand + 5);
    expect(game.player.x).toBe(x);
    runTo(game, CYCLONE_BLOWS[0].start + 1);
    expect(thrownIn(game)).toBeUndefined();
  });

  it('throws to the side most of them stand on, and never past the edge of the screen', () => {
    const { game } = ultimate([40, -40, -50]);
    runTo(game, FLY_AT + 1);
    expect(game.player.facing).toBe(-1);
    runTo(game, BACK_AT - 1);
    expect(thrownIn(game).x).toBeGreaterThanOrEqual(game.camera.x);
  });

  it('whips them in the air with a shadow on the other side, so each blow lands twice', () => {
    const { game, raiders } = ultimate([60]);
    runTo(game, AIR_AT - 1);
    const lifted = hurt(raiders[0]);
    runTo(game, HANG_AT - 1);
    const { airBlows, airBlow } = BLUE_CYCLONE;
    expect(hurt(raiders[0]) - lifted).toBeGreaterThanOrEqual(airBlows.length * 2 * airBlow.damage);
    expect(onRoad(game, raiders[0])).toBe(false);
    expect(onRoad(game, game.player)).toBe(false);
  });

  it('carries them round him in the cyclone, off the road and on both sides', () => {
    const { game, raiders } = ultimate([60, 110, -50]);
    runTo(game, CYCLONE_AT + 20);
    const sides = new Set();
    while (game.player.stateTime < BLAST_AT - 1) {
      runTicks(game, 1);
      raiders.forEach((raider) => {
        expect(onRoad(game, raider)).toBe(false);
        sides.add(Math.sign(raider.x - game.player.x));
      });
    }

    expect(sides).toContain(1);
    expect(sides).toContain(-1);
  });

  it('turns the painted cyclone behind the fighters until the blast', () => {
    const { game } = ultimate([60]);
    runTo(game, CYCLONE_AT + 1);
    const cyclone = game.summons.find(({ sprite }) => sprite === 'bluetigerCyclone');
    expect(cyclone.behind).toBe(true);
    runTo(game, BLAST_AT - 1);
    expect(game.summons).toContain(cyclone);
    runTo(game, BLAST_AT + 3);
    expect(game.summons).not.toContain(cyclone);
    expect(game.summons.some(({ sprite }) => sprite === 'bluetigerBoom')).toBe(true);
  });

  it('lets nobody fall before the blast, then brings weak raiders down', () => {
    const { game, raiders } = ultimate([60, 110]);
    raiders.forEach((raider) => Object.assign(raider, { hp: 20 }));
    runTo(game, BLAST_AT - 1);
    expect(raiders.map(({ hp }) => hp)).toEqual([1, 1]);
    runTo(game, BLAST_AT + 2);
    expect(raiders.map(({ state }) => state)).toEqual(['ko', 'ko']);
  });

  it('leaves a boss standing on the road after it all', () => {
    const { game, raiders } = ultimate([60], 'juggernaut');
    runTo(game, RISE_AT);
    runTo(game, BLUE_CYCLONE.end + 5);
    runTicks(game, 120);
    expect(raiders[0].hp).toBeGreaterThan(0);
    expect(onRoad(game, raiders[0])).toBe(true);
    expect(raiders[0].state).not.toBe('down');
  });

  it('plays his ultimate out with nobody on the road, and ends on his feet', () => {
    const { game } = ultimate([]);
    runTo(game, BLUE_CYCLONE.end + 5);
    expect(game.player.state).not.toBe('ult');
    expect(game.player.blowRush).toBeNull();
    expect(onRoad(game, game.player)).toBe(true);
  });
});
