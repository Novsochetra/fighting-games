import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { SIEGE_BRUTE_KIT as KIT } from '../../../src/data/enemies/boss-kits/siege-brute.js';
import { SIEGE_BRUTE_MOVES as MOVES } from '../../../src/data/enemies/moves/siege-brute-moves.js';
import { nextMove } from '../../../src/sim/bosses/siege-brute/next-move.js';
import { seededRandom } from '../../support/seeded-random.js';
import { duelWithSiegeBrute } from '../../support/siege-brute-duel.js';

const originalRandom = Math.random;
const skills = KIT.skills.map(({ move }) => move);
const done = (id) => ({ id, ...MOVES[id] });

function freshDuel(health = 1) {
  const game = duelWithSiegeBrute();
  const { boss } = game;
  boss.hp = boss.maxHp * health;
  Object.assign(boss.duel, { bag: [], lastSkill: null, sinceRest: 0 });

  return { game, boss };
}

function choose({ game, boss }, count) {
  const chosen = [];
  let last = null;
  while (chosen.length < count) {
    last = done(nextMove(game, boss, last));
    if (last.id !== KIT.waits) {
      chosen.push(last.id);
    }
  }

  return chosen;
}

describe('what the Siege Brute does next', () => {
  beforeEach(() => {
    Math.random = seededRandom(9);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('is the plainest two first, and each of his five once before any comes again', () => {
    const many = choose(freshDuel(), 16).filter((id) => skills.includes(id));
    expect(many.slice(0, 2)).toEqual(skills.slice(0, 2));
    expect(many.slice(0, 5).sort()).toEqual([...skills].sort());
  });

  it('is to get his breath back after every charge', () => {
    const chosen = choose(freshDuel(), 40);
    chosen.forEach((id, i) => {
      if (id === 'siegeCharge' && i + 1 < chosen.length) {
        expect(chosen[i + 1]).toBe('siegeSpent');
      }
    });
    expect(chosen).toContain(KIT.rest);
  });

  it('is a roar once under half, and the harder moves after', () => {
    const chosen = choose(freshDuel(0.45), 20);
    expect(chosen[0]).toBe(KIT.phaseTwo.opener);
    Object.entries(KIT.phaseTwo.swaps).forEach(([plain, harder]) => {
      expect(chosen).toContain(harder);
      expect(chosen).not.toContain(plain);
    });
  });

  it('is his ultimate once he is weak, then to overheat, and not again for a long time', () => {
    const { game, boss } = freshDuel(0.2);
    boss.duel.roused = true;
    const chosen = choose({ game, boss }, 10);
    expect(chosen.slice(0, 2)).toEqual([KIT.ultimate.move, KIT.rest]);
    expect(chosen.filter((id) => id === KIT.ultimate.move)).toHaveLength(1);
  });

  it('is to stand while every hero is down', () => {
    const { game, boss } = freshDuel(0.2);
    game.player.state = 'ko';
    expect(nextMove(game, boss, done(skills[0]))).toBe(KIT.waits);
  });
});
