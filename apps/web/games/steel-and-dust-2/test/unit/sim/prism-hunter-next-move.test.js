import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { PRISM_HUNTER_KIT as KIT } from '../../../src/data/enemies/boss-kits/prism-hunter.js';
import { PRISM_HUNTER_MOVES as MOVES } from '../../../src/data/enemies/moves/prism-hunter-moves.js';
import { nextMove } from '../../../src/sim/bosses/prism-hunter/next-move.js';
import { at, duelWithPrismHunter, meetPrismHunter } from '../../support/prism-hunter-duel.js';
import { seededRandom } from '../../support/seeded-random.js';

const originalRandom = Math.random;
const skills = KIT.skills.map(({ move }) => move);
const done = (id) => ({ id, ...MOVES[id] });

function freshDuel(health = 1) {
  const game = duelWithPrismHunter();
  const { boss } = game;
  boss.hp = boss.maxHp * health;
  Object.assign(boss.duel, { bag: [], lastSkill: null, sinceRest: 0 });

  return { game, boss };
}

function choose({ game, boss }, count) {
  const chosen = [];
  let last = done(KIT.rises);
  while (chosen.length < count) {
    last = done(nextMove(game, boss, last));
    if (last.id !== KIT.waits) {
      chosen.push(last.id);
    }
  }

  return chosen;
}

describe('what the Prism Hunter does next', () => {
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

  it('is to kneel after every third', () => {
    const chosen = choose(freshDuel(), 12);
    chosen.forEach((id, i) => expect(id === KIT.rest, `${i}`).toBe(i % 4 === 3));
  });

  it('is to lose a mirror once under half, and two beams for one after', () => {
    const chosen = choose(freshDuel(0.45), 14);
    expect(chosen[0]).toBe(KIT.phaseTwo.opener);
    expect(chosen.filter((id) => id === KIT.phaseTwo.opener)).toHaveLength(1);
    expect(chosen).toContain('hunterTwoBeams');
    expect(chosen).not.toContain('hunterLowBeam');
  });

  it('is his cage once he is weak, then to kneel for long, and not again for a long time', () => {
    const { game, boss } = freshDuel(0.2);
    boss.duel.roused = true;
    const chosen = choose({ game, boss }, 10);
    expect(chosen.slice(0, 2)).toEqual([KIT.ultimate.move, 'hunterKneelsLong']);
    expect(chosen.filter((id) => id === KIT.ultimate.move)).toHaveLength(1);
  });

  it('is to stand while every hero is down', () => {
    const { game, boss } = freshDuel(0.2);
    game.player.state = 'ko';
    expect(nextMove(game, boss, done(skills[0]))).toBe(KIT.waits);
  });

  it('is to sleep on till a hero comes near, and then to rise', () => {
    const game = meetPrismHunter();
    const { boss, player } = game;
    player.x = at(12);
    expect(nextMove(game, boss, done(KIT.greeting))).toBe(KIT.greeting);
    player.x = boss.x - 120;
    expect(nextMove(game, boss, done(KIT.greeting))).toBe(KIT.rises);
  });
});
