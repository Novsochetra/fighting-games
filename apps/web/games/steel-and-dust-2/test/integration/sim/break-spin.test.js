import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { SHADOW_CREW } from '../../../src/data/ultimates/shadow-crew.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { heroAnimation } from '../../../src/sim/hero-animation.js';
import { continueAs, equipWeapon } from '../../../src/sim/stage/flow.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createPlayingGame, runTicks, tap } from '../../support/test-game.js';

const originalRandom = Math.random;

function addRaider(game, offset) {
  spawnEnemy(game, 'grunt', 1);
  const raider = game.fighters.at(-1);
  Object.assign(raider, { entering: false, x: game.player.x + offset, hp: 400, maxHp: 400 });
  raider.ai.cooldown = 999;

  return raider;
}

function fight(offsets = []) {
  const game = createPlayingGame({ settings: { hero: 'breakspin' } });
  runTicks(game, 30);
  game.player.facing = 1;

  return { game, raiders: offsets.map((offset) => addRaider(game, offset)) };
}

const hurt = ({ hp, maxHp }) => maxHp - hp;

function summonsOver(game, ticks) {
  const seen = new Set();
  for (let i = 0; i < ticks; i++) {
    runTicks(game, 1);
    game.summons.forEach((summon) => seen.add(summon));
  }

  return [...seen];
}

describe('Break Spin', () => {
  beforeEach(() => {
    Math.random = seededRandom(23);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('strikes with each of his ground techniques and throws the fire each names', () => {
    for (const [id, sprite, offset] of [
      ['S1', 'breakspinLance', 44],
      ['S2', 'breakspinRing', 20],
      ['S3', 'breakspinRing', 20],
    ]) {
      const { game, raiders } = fight([offset]);
      startMove(game, game.player, id);
      const fires = summonsOver(game, 60).map((summon) => summon.sprite);
      expect(hurt(raiders[0]), id).toBeGreaterThan(0);
      expect(fires, id).toEqual(expect.arrayContaining([sprite, 'breakspinBlow']));
    }
  });

  it('bounces off the raider his drop kick lands on, in a back flip', () => {
    const { game, raiders } = fight([44]);
    const { player } = game;
    Object.assign(player, { airborne: true, state: 'air', y: player.y - 60, vy: 0 });
    startMove(game, player, 'AS');
    for (let i = 0; i < 60 && !player.flip; i++) {
      runTicks(game, 1);
    }

    expect(player.flip.to).toEqual(['drop_kick', 3]);
    expect(player.state).toBe('air');
    expect(hurt(raiders[0])).toBeGreaterThan(0);
  });

  it('climbs with the raiders in his handstand kick', () => {
    const { game } = fight([16]);
    startMove(game, game.player, 'S3');
    let highest = GROUND_Y;
    for (let i = 0; i < 40; i++) {
      runTicks(game, 1);
      highest = Math.min(highest, game.player.y);
    }

    expect(highest).toBeLessThan(GROUND_Y - 20);
  });

  it('dashes low with fire at his heels, and leaves the push-off and the skid for the ground', () => {
    const { game } = fight();
    tap(game, 'dash');
    const frames = [];
    const sprites = new Set();
    while (game.player.state === 'dash') {
      frames.push(heroAnimation(game.player)[1]);
      game.summons.forEach(({ sprite }) => sprites.add(sprite));
      runTicks(game, 1);
    }

    expect([...new Set(frames)]).toEqual([0, 1, 2, 3]);
    expect(sprites).toEqual(new Set(['breakspinLance']));
    expect(game.player.afterimages.every(({ crisp }) => crisp)).toBe(true);
    runTicks(game, 30);
    expect(game.summons).toEqual([]);
    expect(game.player.afterimages).toEqual([]);
  });

  it('leaves the dash of every other hero as it was', () => {
    const game = createPlayingGame({ settings: { hero: 'moss' } });
    runTicks(game, 30);
    tap(game, 'dash');
    expect(game.player.dashFrame).toBeNull();
    expect(game.summons).toEqual([]);
  });

  it('leaves a fire shadow on the back kick of his string, which strikes once more', () => {
    const { game, raiders } = fight([20]);
    startMove(game, game.player, 'L4');
    const shadows = summonsOver(game, 40).filter(({ kind }) => kind === 'fireShadow');
    expect(shadows).toHaveLength(1);
    expect(shadows[0].hitTargets.has(raiders[0])).toBe(true);
    expect(game.summons.filter(({ kind }) => kind === 'fireShadow')).toEqual([]);
  });

  it('fights bare-handed: a weapon he finds burns away and fills his ULT bar', () => {
    const { game } = fight();
    game.ultMeter = 10;
    equipWeapon(game, 'axe');
    expect(game.player.weapon.id).toBe('fists');
    const { x, y } = game.player;
    game.pickups.push({ item: 'sword', x, y, vx: 0, vy: 0, landed: true, taken: false, time: 0 });
    runTicks(game, 2);
    expect(game.player.weapon.id).toBe('fists');
    expect(game.ultMeter).toBe(35);
    expect(game.pickups).toEqual([]);
  });

  it('drops the weapon of the hero he comes back for, who had picked it up', () => {
    const game = createPlayingGame({ settings: { hero: 'moss' } });
    equipWeapon(game, 'axe');
    continueAs(game, 'breakspin');
    expect(game.player.weapon.id).toBe('fists');
  });

  it('rushes, calls his fire shadows, dives and burns the road, and hurts every raider', () => {
    const { game, raiders } = fight([70, 140, -60]);
    game.ultMeter = 100;
    tap(game, 'ult');
    expect(game.ultFreeze).toBe(SHADOW_CREW.intro);
    const kinds = new Set();
    let ticks = 0;
    for (; game.player.state === 'ult' && ticks < 500; ticks++) {
      runTicks(game, 1);
      game.summons.forEach(({ kind, sprite }) => kinds.add(kind === 'burst' ? sprite : kind));
    }

    expect(kinds).toContain('fireShadow');
    expect(kinds).toContain('breakspinBeams');
    expect(kinds).toContain('breakspinWave');
    for (const raider of raiders) {
      expect(hurt(raider)).toBeGreaterThan(SHADOW_CREW.wave.damage + SHADOW_CREW.landing.damage);
    }

    expect(ticks).toBeLessThan(330);
    expect(game.player).toMatchObject({ state: 'idle', airborne: false });
  });
});
