import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import {
  HAMMER,
  PULL,
  REST,
  RISE,
  SUN,
  SWEEP,
  TWIN,
} from '../../../src/data/enemies/gravity-warden-beats.js';
import { isExposed } from '../../../src/sim/combat/exposed.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import {
  court,
  duelWithGravityWarden,
  heal,
  meetGravityWarden,
  playMove,
} from '../../support/gravity-warden-duel.js';
import { seededRandom } from '../../support/seeded-random.js';
import { press, release, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const HOPS_AFTER = 4;

// holds the actions down from the first tick to the last of each
const holding =
  (game, ...holds) =>
  (tick) => {
    for (const [action, from, to] of holds) {
      if (tick === from) {
        press(game, action);
      }

      if (tick === to) {
        release(game, action);
      }
    }
  };

describe('the Gravity Warden', () => {
  beforeEach(() => {
    Math.random = seededRandom(31);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('comes down through the pieces of his ring, wakes and is named', () => {
    const game = meetGravityWarden();
    const { boss } = game;
    runTicks(game, 10);
    expect(boss.move.id).toBe('wardenRise');
    expect(boss.duel.hidden).toBe(true);
    expect(game.banner?.text).not.toBe('Gravity Warden');
    runTicks(game, RISE.there - 9);
    expect(boss.duel).toMatchObject({ hidden: false, above: 0, eyes: 0 });
    runTicks(game, RISE.named - RISE.there);
    expect(boss.duel.eyes).toBeNull();
    expect(game.banner).toMatchObject({ text: 'Gravity Warden' });
    expect(boss.shown).toBe(true);
  });

  it('brings his hammer down where the hero stood', () => {
    const game = duelWithGravityWarden();
    expect(playMove(game, 'wardenHammer', { ticks: HAMMER.over })).toBeGreaterThan(0);
  });

  it('misses with it a hero who steps back and jumps the wave', () => {
    for (const offset of [100, 190, 300]) {
      const game = duelWithGravityWarden();
      const away = game.boss.x > court.left + offset ? 'left' : 'right';
      const { lock, lands } = HAMMER;
      const steer = holding(game, [away, lock, lands + 20], ['jump', lands, lands + 14]);
      expect(playMove(game, 'wardenHammer', { ticks: HAMMER.over, offset, steer })).toBe(0);
    }
  });

  it('misses with it a hero who steps in under him, where no wave runs', () => {
    const game = duelWithGravityWarden();
    const towards = game.boss.x > court.left + 190 ? 'right' : 'left';
    const steer = holding(game, [towards, HAMMER.lock, HAMMER.lands + 10]);
    expect(playMove(game, 'wardenHammer', { ticks: HAMMER.over, offset: 190, steer })).toBe(0);
  });

  it('strikes twice as wide with both hammers, and stones fall on their marks after', () => {
    const game = duelWithGravityWarden();
    let marked = 0;
    const steer = () => {
      marked = Math.max(marked, game.projectiles.filter((shot) => shot.marked).length);
    };
    expect(playMove(game, 'wardenTwin', { ticks: TWIN.over, steer })).toBeGreaterThan(0);
    expect(marked).toBe(4);
  });

  it('sweeps down one who stands, and passes under one who jumps as the arm sets off', () => {
    for (const offset of [60, 190, 330]) {
      const game = duelWithGravityWarden();
      const stays = playMove(game, 'wardenSweep', { ticks: SWEEP.over, offset });
      expect(stays, `standing at ${offset}`).toBeGreaterThan(0);

      for (const jumps of [SWEEP.goes - 8, SWEEP.goes]) {
        const again = duelWithGravityWarden();
        const steer = holding(again, ['jump', jumps, jumps + 14]);
        const lost = playMove(again, 'wardenSweep', { ticks: SWEEP.over, offset, steer });
        expect(lost, `jumping on ${jumps} at ${offset}`).toBe(0);
      }
    }
  });

  it('draws a hero in, but not one who walks away, and the ring from his chest is outrun', () => {
    const game = duelWithGravityWarden();
    const from = game.boss.x - court.left - 90;
    expect(playMove(game, 'wardenPull', { ticks: PULL.over, offset: from })).toBeGreaterThan(0);

    const again = duelWithGravityWarden();
    const [blink] = PULL.blinks;
    const steer = holding(again, ['left', blink, PULL.bursts + 4]);
    expect(playMove(again, 'wardenPull', { ticks: PULL.over, offset: from, steer })).toBe(0);
  });

  it.each([
    ['wardenPull', PULL.draws + 10, true],
    ['wardenBurntOut', REST.sinks + 10, true],
    ['wardenHammer', HAMMER.lands, false],
    ['wardenSweep', SWEEP.goes, false],
  ])('in %s his chest is open at tick %i: %s', (name, ticks, isOpen) => {
    const game = duelWithGravityWarden();
    playMove(game, name, { ticks });
    expect(isExposed(game.boss)).toBe(isOpen);
  });

  it('throws a ball that bursts on the hero who stays under it', () => {
    const game = duelWithGravityWarden();
    const ticks = SUN.thrown + SUN.flies + HOPS_AFTER;
    expect(playMove(game, 'wardenSun', { ticks })).toBeGreaterThan(0);

    const again = duelWithGravityWarden();
    const steer = holding(again, ['left', SUN.thrown + 40, ticks]);
    expect(playMove(again, 'wardenSun', { ticks, offset: 90, steer })).toBe(0);
  });

  it('burns out after every third move of his', () => {
    const game = duelWithGravityWarden();
    const { boss } = game;
    const seen = [];
    for (let i = 0; i < 1800; i++) {
      heal(game);
      runTicks(game, 1);
      if (boss.move && boss.move.id !== seen[seen.length - 1]) {
        seen.push(boss.move.id);
      }
    }

    const skills = seen.filter((id) => id !== 'wardenHover');
    expect(skills.slice(0, 2)).toEqual(['wardenHammer', 'wardenSweep']);
    expect([skills[3], skills[7]]).toEqual(['wardenBurntOut', 'wardenBurntOut']);
    expect(skills).not.toContain(undefined);
  });

  it('roars once as he loses half of his health, and is quicker after', () => {
    const game = duelWithGravityWarden();
    const { boss } = game;
    boss.hp = boss.maxHp * 0.49;
    startMove(game, boss, 'wardenHover');
    let roars = 0;
    for (let i = 0; i < 900; i++) {
      heal(game);
      runTicks(game, 1);
      roars += boss.move?.id === 'wardenWrath' && boss.moveTime === 1 ? 1 : 0;
    }

    expect(roars).toBe(1);
    expect(boss.duel.roused).toBe(true);
  });
});
