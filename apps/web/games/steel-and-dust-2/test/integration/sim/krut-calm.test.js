import { afterAll, afterEach, beforeAll, beforeEach, describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { closeCourt, openCourt } from '../../support/krut-court.js';
import { krutArena, playWhile } from '../../support/krut-arena.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
let court = null;

function calm({ game, krut }) {
  knockOut(game, krut, 1);
  const phases = [];
  for (let i = 0; i < 1200 && krut.yielding.phase !== 'rest'; i++) {
    if (phases.at(-1) !== krut.yielding.phase) {
      phases.push(krut.yielding.phase);
    }

    runTicks(game, 1);
  }

  return phases;
}

describe('the end of the fight with Krut', () => {
  beforeAll(() => {
    court = openCourt();
  });
  afterAll(closeCourt);
  beforeEach(() => {
    Math.random = seededRandom(8);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('is his calming: he bows, walks to his niche, steps up into it and is stone', () => {
    const heard = [];
    const arena = krutArena({ court, io: { sfx: (key) => heard.push(key) } });
    const { game, krut, left } = arena;
    const phases = calm(arena);

    expect(phases).toEqual([
      'start',
      'glide',
      'fold',
      'look',
      'bow',
      'walk',
      'step',
      'raise',
      'stone',
    ]);
    expect(krut.x).toBeCloseTo(left + 172, 0);
    expect(krut.y).toBeCloseTo(GROUND_Y - 35, 0);
    expect(heard).not.toContain('voiceBossKo');
    expect(game.lootTime).toBeGreaterThan(0);
    expect(game.projectiles.some(({ kind }) => kind === 'krutKeepsake')).toBe(true);

    runTicks(game, 700);
    expect(game.clearTime).toBeGreaterThan(0);
    expect(game.fighters).toContain(krut);
  });

  // chest, coins and +5000 lay over him as he turned to stone
  it('holds all loot and every number until he is stone, and brings the chest up clear of him', () => {
    const arena = krutArena({ court });
    const { game, krut, left } = arena;
    const raider = spawnRaiderAt(game, 'runner', { x: left + 120, y: GROUND_Y });
    knockOut(game, krut, 1);
    const said = {};
    const shown = [];
    for (let tick = 0; tick < 1200 && krut.yielding.phase !== 'rest'; tick++) {
      said[game.banner?.text] ??= krut.yielding.phase;
      runTicks(game, 1);
      if (krut.yielding.phase !== 'rest') {
        shown.push(...game.chests, ...game.loot, ...game.floaters);
      }
    }

    expect(raider.state).toBe('ko');
    expect(shown).toEqual([]);
    expect(said['Krut is calm']).toBe('start');
    expect(game.banner.text).toBe('Grab the loot');
    expect(Math.abs(game.chests[0].x - (left + 172))).toBeGreaterThanOrEqual(90);
    // and of a phone's buttons
    expect(game.chests[0].x).toBeLessThanOrEqual(left + 384 - 110);
  });

  it('is looked at for three seconds, and leaves time to fetch the loot, before the clear is called', () => {
    const arena = krutArena({ court });
    calm(arena);
    runTicks(arena.game, 170);
    expect(arena.game.clearTime).toBe(0);
    runTicks(arena.game, 500);
    expect(arena.game.clearTime).toBeGreaterThan(0);
  });

  // he was set back at the screen's edge in one tick
  it.each(['krutIntoStorm', 'krutInStorm', 'krutStormSwoop'])(
    'comes in on the wing when he is beaten off the screen, in %s',
    (id) => {
      const arena = krutArena({ court });
      const { game, krut, left } = arena;
      game.player.invincible = 9999;
      startMove(game, krut, id);
      playWhile(arena, () => krut.x < left + 384 && krut.x > left);
      knockOut(game, krut, 1);
      let { x } = krut;
      let farthest = 0;
      for (let tick = 0; tick < 200; tick++) {
        runTicks(game, 1);
        farthest = Math.max(farthest, Math.abs(krut.x - x));
        x = krut.x;
      }

      expect(farthest).toBeLessThan(8);
      expect(krut.x).toBeCloseTo(left + 192, 0);
    },
  );

  it('never says he is down or dead', () => {
    const arena = krutArena({ court });
    knockOut(arena.game, arena.krut, 1);
    expect(arena.game.banner.text).toBe('Krut is calm');
  });

  it('stops the wind and lets his standing feathers go', () => {
    const arena = krutArena({ court });
    const { game, krut } = arena;
    game.player.invincible = 9999;
    startMove(game, krut, 'krutFeathers');
    runTicks(game, 90);
    startMove(game, krut, 'krutRear');
    runTicks(game, 20);
    calm(arena);
    expect(game.gale).toBeNull();
    expect(game.projectiles.filter(({ kind }) => kind === 'krutFeatherStuck')).toEqual([]);
  });

  it('turns to stone in the middle of a road with no niche of his', () => {
    const arena = krutArena();
    const phases = calm(arena);
    expect(phases).not.toContain('walk');
    expect(arena.krut.x).toBeCloseTo(192, 0);
  });
});
