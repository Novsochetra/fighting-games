import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { GRAVITY_WARDEN_KIT as KIT } from '../../../src/data/enemies/boss-kits/gravity-warden.js';
import { GRAVITY_WARDEN_MOVES as MOVES } from '../../../src/data/enemies/moves/gravity-warden-moves.js';
import { nextMove } from '../../../src/sim/bosses/gravity-warden/next-move.js';
import { duelWithGravityWarden } from '../../support/gravity-warden-duel.js';
import { seededRandom } from '../../support/seeded-random.js';

const originalRandom = Math.random;
const skills = KIT.skills.map(({ move }) => move);
const done = (id) => ({ id, ...MOVES[id] });

function freshDuel(health = 1) {
  const game = duelWithGravityWarden();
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

describe('what the Gravity Warden does next', () => {
  beforeEach(() => {
    Math.random = seededRandom(9);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('is each of his five moves once before any comes again, the plainest two first', () => {
    const five = choose(freshDuel(), 6).filter((id) => id !== KIT.rest);
    expect(five.slice(0, 2)).toEqual(skills.slice(0, 2));
    expect([...five].sort()).toEqual([...skills].sort());
  });

  it('is never the same move twice in a row, over the end of a round too', () => {
    const many = choose(freshDuel(), 60).filter((id) => id !== KIT.rest);
    many.slice(1).forEach((id, i) => expect(id).not.toBe(many[i]));
  });

  it('is to burn out after every third', () => {
    const chosen = choose(freshDuel(), 12);
    chosen.forEach((id, i) => expect(id === KIT.rest, `${i}`).toBe(i % 4 === 3));
  });

  it('is a roar once under half, and the harder moves after', () => {
    const chosen = choose(freshDuel(0.45), 14);
    expect(chosen[0]).toBe(KIT.phaseTwo.opener);
    expect(chosen.filter((id) => id === KIT.phaseTwo.opener)).toHaveLength(1);
    Object.entries(KIT.phaseTwo.swaps).forEach(([plain, harder]) => {
      expect(chosen).toContain(harder);
      expect(chosen).not.toContain(plain);
    });
  });

  it('is his ultimate once he is weak, then to burn out, and not again for a long time', () => {
    const { game, boss } = freshDuel(0.2);
    boss.duel.roused = true;
    const chosen = choose({ game, boss }, 10);
    expect(chosen.slice(0, 2)).toEqual([KIT.ultimate.move, KIT.rest]);
    expect(chosen.filter((id) => id === KIT.ultimate.move)).toHaveLength(1);
  });

  it('is to hang still while every hero is down', () => {
    const { game, boss } = freshDuel(0.2);
    game.player.state = 'ko';
    expect(nextMove(game, boss, done(skills[0]))).toBe(KIT.waits);
  });
});
