import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { BOSS_KITS } from '../../../src/data/enemies/boss-kits/index.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { applyHit } from '../../../src/sim/combat/apply-hit.js';
import { PLACE, playMove, itIsUp } from '../../support/false-naga-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const kit = BOSS_KITS.falseNaga;
// a blow counts double while it rests, and its plates shed near half of it at any other time
const shed = (damage) => Math.round(damage * ENEMY_TYPES.falseNaga.shedsBlows);
const HEAVY = { damage: 20, hitstop: 0, hitstun: 20, knockback: [5, -2] };

function strike(game, boss, move = HEAVY) {
  Object.assign(boss, { invincible: 0 });

  return applyHit(game, { attacker: game.player, target: boss, move, x: boss.x, y: boss.y - 30 });
}

describe('the rests of the False Naga', () => {
  beforeEach(() => {
    Math.random = seededRandom(97);
  });

  afterEach(() => {
    Math.random = originalRandom;
  });

  it('rests for a good while even when it is struck down to a mark, and then answers', () => {
    const { game, boss, heard } = itIsUp({ at: 'middle' });
    playMove(game, boss, 'overheats', 12);
    boss.hp = boss.maxHp * kit.phaseTwo.below;
    let rested = 0;
    while (boss.move?.id === 'overheats') {
      runTicks(game, 1);
      rested++;
    }

    expect(rested).toBeGreaterThanOrEqual(45);
    expect(rested).toBeLessThan(ENEMY_MOVES.overheats.active - 12);
    expect(boss.move?.id).toBe('ventsBlow');
    runTicks(game, ENEMY_MOVES.ventsBlow.startup);
    expect(heard).toContain('falseNagaVentsBlow');
    runTicks(game, 60);
    expect(boss.move?.id).toBe('slabsGo');
  });

  it('blows off vent by vent once its neck is down, and steams on till it is cold', () => {
    const { game, boss } = itIsUp({ at: 'middle' });
    const steam = (sprites = ['falseNagaBlow', 'falseNagaSteam']) =>
      game.summons.filter(({ sprite }) => sprites.includes(sprite));
    const steamOf = (sprites) => steam(sprites).length;
    const { startup, active } = playMove(game, boss, 'overheats', 1);
    runTicks(game, startup);
    expect(steamOf(['falseNagaBlow'])).toBe(0);
    runTicks(game, 12);
    expect(steamOf(['falseNagaBlow'])).toBe(1);
    expect(boss.pool.lean.time).toBeGreaterThan(12);
    runTicks(game, 12);
    expect(steamOf(['falseNagaBlow'])).toBe(3);
    expect(new Set(steam().map(({ x }) => x)).size).toBe(3);
    expect(steam().every(({ behind }) => behind === 'back')).toBe(true);

    const drawn = [];
    for (let i = 0; i < active - 72; i++) {
      runTicks(game, 1);
      drawn.push(steamOf());
    }

    expect(Math.min(...drawn)).toBeGreaterThan(0);
    expect(Math.max(...drawn)).toBeLessThanOrEqual(4);
  });

  it('blows a hero back who stays before it as it breaks off its rest, and hardly hurts him', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 130 });
    const { hp, x } = game.player;
    playMove(game, boss, 'ventsBlow', ENEMY_MOVES.ventsBlow.startup - 1);
    expect(game.player.hp).toBe(hp);
    runTicks(game, 24);

    expect(hp - game.player.hp).toBeGreaterThan(0);
    expect(hp - game.player.hp).toBeLessThan(8);
    expect(x - game.player.x).toBeGreaterThan(14);
  });

  const beat = (next) => ({ next, turned: true, last: false, from: null, stoodWith: null });

  it('lets a whole flurry count while it rests, whatever beat it is at', () => {
    for (const next of [1, 2, 3]) {
      const { game, boss } = itIsUp({ at: 'middle' });
      boss.ai.beats = { ...beat(next), from: boss.maxHp * 0.5 };
      boss.hp = boss.maxHp * 0.5;
      playMove(game, boss, 'overheats', 20);
      const { hp } = boss;
      for (let i = 0; i < 6; i++) {
        strike(game, boss, { ...HEAVY, damage: 10 });
      }

      expect(hp - boss.hp).toBe(6 * 2 * 10);
    }
  });

  it('is never proof against blows for a whole beat, however low the last rest left it', () => {
    const { game, boss } = itIsUp({ at: 'middle' });
    boss.hp = Math.ceil(boss.maxHp * 0.32);
    boss.ai.beats = beat(1);
    boss.ai.cooldown = 0;
    runTicks(game, 2);
    expect(boss.move?.id).toBe('droneCalls');
    const { hp } = boss;
    for (let i = 0; i < 3; i++) {
      strike(game, boss, { ...HEAVY, damage: 12 });
    }

    expect(hp - boss.hp).toBe(3 * shed(12));
  });

  it('always comes to its rest after its blades, though it is struck as they lie there', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 130 });
    playMove(game, boss, 'bladeTail', 68);
    for (let i = 0; i < 3; i++) {
      strike(game, boss);
      runTicks(game, 14);
    }

    expect(boss.move?.id).toBe('overheats');
  });

  it.each(['droneCall', 'hotShots'])('is not put off %s by a hero who strikes it', (id) => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 130 });
    playMove(game, boss, id, 20);
    for (let i = 0; i < 4; i++) {
      strike(game, boss, { ...HEAVY, damage: 16 });
      runTicks(game, 6);
      expect(boss.move?.id).toBe(id);
    }
  });
});

describe('a blow on it', () => {
  it('pushes it a few steps through the water and no further, and it comes back', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 130 });
    strike(game, boss, { ...HEAVY, launch: true, knockback: [7, -5] });
    let furthest = 0;
    for (let i = 0; i < 40; i++) {
      runTicks(game, 1);
      furthest = Math.max(furthest, Math.abs(boss.x - PLACE.middle));
    }

    expect(furthest).toBeGreaterThan(4);
    expect(furthest).toBeLessThanOrEqual(8);
    expect(boss.x).toBeCloseTo(PLACE.middle);
  });

  it('counts double while its neck lies on the stones, is written largest and rings', () => {
    const { game, boss, heard } = itIsUp({ at: 'middle', hero: 130 });
    playMove(game, boss, 'overheats', 20);
    heard.length = 0;
    const { hp } = boss;
    strike(game, boss, { ...HEAVY, damage: 6 });

    expect(hp - boss.hp).toBe(12);
    expect(game.floaters.at(-1)).toMatchObject({ text: '12', size: 3 });
    expect(game.floaters.at(-1).y).toBeLessThan(boss.y - 58);
    expect(game.floaters.at(-1).x).toBeGreaterThan(boss.x + 10);
    expect(heard).toContain('falseNagaStruck');
  });

  it('counts little more than half at any other time, and strikes sparks off its plates', () => {
    const { game, boss, heard } = itIsUp({ at: 'middle', hero: 130 });
    const { hp } = boss;
    strike(game, boss, { ...HEAVY, damage: 10 });
    const taken = hp - boss.hp;

    expect(taken).toBeGreaterThanOrEqual(5);
    expect(taken).toBeLessThanOrEqual(6);
    expect(game.floaters.at(-1).text).toBe(String(taken));
    expect(heard).toContain('falseNagaPlate');
    playMove(game, boss, 'overheats', 20);
    heard.length = 0;
    strike(game, boss, { ...HEAVY, damage: 10 });
    expect(heard).not.toContain('falseNagaPlate');
  });

  it('staggers it by its own weight, whatever its plates take of it', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 130 });
    strike(game, boss, { ...HEAVY, damage: 14 });

    expect(boss.state).toBe('hurt');
  });

  it('has the numbers of blows on it come up clear of its head as it stands', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 130 });
    strike(game, boss, HEAVY);

    expect(game.floaters.at(-1).size).toBeLessThan(3);
    expect(game.floaters.at(-1).x).toBeGreaterThan(boss.x + 20);
  });

  it('lights it up once, and not again at every blow of a flurry', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 130 });
    playMove(game, boss, 'bladeTail', 4);
    const flashes = [];
    for (let i = 0; i < 9; i++) {
      strike(game, boss, { ...HEAVY, damage: 2 });
      runTicks(game, 1);
      flashes.push(boss.armorFlash);
    }

    expect(flashes).toEqual([...flashes].sort((first, second) => second - first));
  });
});
