import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { heroMoves } from '../../../src/data/styles/index.js';
import { WRATH_OF_THUNDER } from '../../../src/data/ultimates/wrath-of-thunder.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { heroAnimation } from '../../../src/sim/hero-animation.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { equipWeapon } from '../../../src/sim/stage/flow.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import {
  DARK_AT,
  HANG_AT,
  ROLL_AT,
  SLAM_AT,
  SPIN_AT,
  WRATH_AT,
} from '../../../src/sim/ultimates/thunder-timing.js';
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
  const game = createPlayingGame({ settings: { hero: 'thundermaster' } });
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

describe('Thunder Master', () => {
  beforeEach(() => {
    Math.random = seededRandom(17);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('reaches farther than the sword his moves grew from', () => {
    const reach = (hero, id) =>
      heroMoves(hero, 'sword')[id].hitbox[0] + heroMoves(hero, 'sword')[id].hitbox[2];
    for (const id of ['L1', 'L2', 'L3', 'L4', 'K1', 'K3', 'C1', 'AL']) {
      expect(reach('thundermaster', id), id).toBeGreaterThan(reach('moss', id));
    }
  });

  it('keeps to his staff: a weapon he is handed changes nothing', () => {
    const { game } = fight();
    equipWeapon(game, 'axe');
    expect(game.player.weapon).toEqual({ id: 'sword', durability: Infinity });
  });

  it('lunges far behind his spear of lightning and knocks down whoever it reaches', () => {
    const { game, raiders } = fight([88]);
    const from = game.player.x;
    startMove(game, game.player, 'S1');
    runTicks(game, 24);
    expect(game.player.x - from).toBeGreaterThan(8);
    expect(hurt(raiders[0])).toBeGreaterThan(8);
    expect(raiders[0].state).toBe('juggle');
  });

  it('kicks round his planted staff, hitting on both sides more than once', () => {
    const { game, raiders } = fight([24, -24]);
    startMove(game, game.player, 'S2');
    runTicks(game, 60);
    const { damage } = heroMoves('thundermaster', 'sword').S2;
    for (const raider of raiders) {
      expect(hurt(raider)).toBeGreaterThan(damage * 2);
    }
  });

  it('keeps them near through heavy, heavy, light: the wheel hits those the staff hit', () => {
    const { game, raiders } = fight([24, 34]);
    game.ultMeter = 200;
    tap(game, 'heavy');
    runTicks(game, 24);
    tap(game, 'heavy');
    runTicks(game, 30);
    const before = raiders.map(hurt);
    tap(game, 'light');
    runTicks(game, 50);
    raiders.forEach((raider, i) => expect(hurt(raider)).toBeGreaterThan(before[i] + 4));
  });

  it('climbs with the raider he spins into', () => {
    const { game, raiders } = fight([14]);
    const from = game.player.y;
    startMove(game, game.player, 'S3');
    runTicks(game, 36);
    expect(game.player.y).toBeLessThan(from - 20);
    expect(raiders[0].y).toBeLessThan(from - 20);
  });

  it('rolls in the air, dives, and shocks the road on both sides where he lands', () => {
    const { game } = fight();
    Object.assign(game.player, { y: game.player.y - 60, airborne: true, state: 'air' });
    startMove(game, game.player, 'AS');
    const frames = new Set();
    const shocks = new Set();
    for (let i = 0; i < 70 && game.player.state === 'attack'; i++) {
      runTicks(game, 1);
      frames.add(heroAnimation(game.player).join(' '));
      game.shockwaves.forEach((wave) => shocks.add(wave));
    }

    expect([...shocks].map(({ direction }) => direction)).toEqual([-1, 1]);
    expect([...shocks].every(({ sprite }) => sprite === 'thundermasterShock')).toBe(true);
    const all = [0, 1, 2, 3, 4, 5, 6, 7, 8].map((frame) => `falling_thunder ${frame}`);
    expect([...frames]).toEqual(expect.arrayContaining(all));
  });

  it.each([
    ['L4', 'iron_stab', 4],
    ['C1', 'iron_stab', 4],
    ['AK', 'hammer_rain', 3],
  ])(
    'plays the lightning of %s from its first frame to its last, its burst as the blow lands',
    (id, strip, burst) => {
      const { game } = fight();
      const { player } = game;
      if (id === 'AK') {
        Object.assign(player, { y: player.y - 90, airborne: true, state: 'air', vy: 0 });
      }

      startMove(game, player, id);
      const shown = new Set();
      while (player.move?.id === id) {
        const [name, frame] = heroAnimation(player);
        const { startup, active } = player.move;
        expect(name).toBe(strip);
        if (player.moveTime >= startup && player.moveTime < startup + active) {
          expect(frame).toBe(burst);
        }

        shown.add(frame);
        runTicks(game, 1);
      }

      expect(shown).toContain(0);
      expect(shown).toContain(11);
    },
  );

  it.each([
    ['L4', 58],
    ['C1', 58],
    ['AK', 44],
  ])('hurts a raider who stands in the lightning of %s, %i ahead', (id, ahead) => {
    const { game, raiders } = fight([ahead]);
    const { player } = game;
    if (id === 'AK') {
      Object.assign(player, { y: player.y - 24, airborne: true, state: 'air', vy: 0 });
    }

    player.x -= heroMoves('thundermaster', 'sword')[id].forward ?? 0;
    startMove(game, player, id);
    runTicks(game, 24);
    expect(hurt(raiders[0])).toBeGreaterThan(8);
  });

  it('holds the raiders in the air from the lift to the slam, then lays them flat at once', () => {
    const { game, raiders } = ultimate([60, 110, -50]);
    runTo(game, SPIN_AT + 12);
    while (game.player.stateTime < SLAM_AT - 1) {
      raiders.forEach((raider) => expect(onRoad(game, raider)).toBe(false));
      runTicks(game, 1);
    }

    runTo(game, SLAM_AT + 1);
    while (game.player.state === 'ult') {
      raiders.forEach((raider) => {
        expect(onRoad(game, raider)).toBe(true);
        expect(raider.state).toBe('down');
      });
      runTicks(game, 1);
    }

    expect(game.player.blowRush).toBeNull();
    expect(onRoad(game, game.player)).toBe(true);
  });

  it('lets nobody fall before the floor lights up, then brings weak raiders down where they lie', () => {
    const { game, raiders } = ultimate([60, 110]);
    game.slowMotion = 40;
    raiders.forEach((raider) => Object.assign(raider, { hp: 20 }));
    runTo(game, WRATH_AT - 1);
    expect(raiders.map(({ hp }) => hp)).toEqual([1, 1]);
    expect(game.slowMotion).toBe(0);

    runTo(game, WRATH_AT + 2);
    expect(raiders.map(({ state }) => state)).toEqual(['ko', 'ko']);
    expect(raiders.every((raider) => onRoad(game, raider))).toBe(true);
  });

  it('strikes with his shadows, and with his rolls, while he is over the road', () => {
    const { game, raiders } = ultimate([60]);
    runTo(game, SPIN_AT - 1);
    const lifted = hurt(raiders[0]);
    runTo(game, ROLL_AT - 1);
    const { shadows, shadow, rolls, roll } = WRATH_OF_THUNDER;
    const spun = hurt(raiders[0]);
    expect(spun - lifted).toBeGreaterThanOrEqual(shadows.length * shadow.damage);
    runTo(game, HANG_AT);
    expect(hurt(raiders[0]) - spun).toBeGreaterThanOrEqual(rolls * roll.damage);
    expect(onRoad(game, game.player)).toBe(false);
  });

  it('calls the thunderbolt down on the tip of his staff, behind the fighters, from both sides', () => {
    const { game } = ultimate([60]);
    runTo(game, DARK_AT);
    const seen = new Set(game.summons);
    while (game.player.stateTime < WRATH_AT - 1) {
      runTicks(game, 1);
      game.summons.forEach((summon) => seen.add(summon));
    }

    const struck = [...seen].filter(({ sprite }) => sprite === 'thundermasterBolt');
    const { player } = game;
    expect(struck.map(({ direction }) => direction)).toEqual([1, -1, 1, -1]);
    for (const bolt of struck) {
      expect(bolt.behind).toBe(true);
      expect((bolt.x - player.x) * player.facing).toBeCloseTo(WRATH_OF_THUNDER.staffTip);
    }
  });

  // the road ahead of him rose a step, and the lightning on the floor ran along over his head
  it('keeps the lightning at his feet with a step in the road just ahead of him', () => {
    const { game } = ultimate([]);
    const { player, terrain } = game;
    const rises = (x) =>
      groundAt(terrain, x + WRATH_OF_THUNDER.staffTip) < groundAt(terrain, x) - 8;
    runTo(game, DARK_AT - 1);
    let x = 60;
    while (!rises(x)) {
      x++;
    }

    Object.assign(player, { x, y: groundAt(terrain, x), facing: 1 });
    runTo(game, DARK_AT + 1);
    const bolt = game.summons.find(({ sprite }) => sprite === 'thundermasterBolt');
    runTo(game, WRATH_AT + 1);
    const floor = game.summons.find(({ sprite }) => sprite === 'thundermasterFloor');
    expect([bolt.y, floor.y]).toEqual([player.y, player.y]);
  });

  it('leaves a boss standing on the road after it all', () => {
    const { game, raiders } = ultimate([60], 'juggernaut');
    runTo(game, WRATH_OF_THUNDER.end + 5);
    runTicks(game, 120);
    expect(raiders[0].hp).toBeGreaterThan(0);
    expect(onRoad(game, raiders[0])).toBe(true);
    expect(raiders[0].state).not.toBe('down');
  });

  it('plays his ultimate out with nobody on the road', () => {
    const { game } = ultimate([]);
    runTo(game, WRATH_OF_THUNDER.end + 5);
    expect(game.player.state).not.toBe('ult');
  });
});
