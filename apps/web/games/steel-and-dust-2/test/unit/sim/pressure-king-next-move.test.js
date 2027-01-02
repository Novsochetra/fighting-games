import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { PRESSURE_KING_KIT as KIT } from '../../../src/data/enemies/boss-kits/pressure-king.js';
import { PRESSURE_KING_MOVES as MOVES } from '../../../src/data/enemies/moves/pressure-king-moves.js';
import { nextMove } from '../../../src/sim/bosses/pressure-king/next-move.js';
import { standsOf } from '../../../src/sim/bosses/pressure-king/place.js';
import { duelWithPressureKing } from '../../support/pressure-king-duel.js';
import { seededRandom } from '../../support/seeded-random.js';

const originalRandom = Math.random;
const skills = KIT.skills.map(({ move }) => move);
const ON_THE_WAY = [KIT.waits, KIT.turns, KIT.walks];
const PACES = 4;
const done = (id) => ({ id, ...MOVES[id] });

function freshDuel({ health = 1, ledges } = {}) {
  const game = duelWithPressureKing({ ledges });
  const { boss } = game;
  boss.hp = boss.maxHp * health;
  Object.assign(boss.duel, { bag: [], lastSkill: null, wanted: null, goes: null });

  return { game, boss };
}

// as each move is over he is asked for the next; a turn and a pace are taken as done
function choose({ game, boss }, count) {
  const chosen = [];
  let last = done(KIT.waits);
  let paces = 0;
  while (chosen.length < count) {
    last = done(nextMove(game, boss, last));
    const { goes } = boss.duel;
    if (last.id === KIT.turns) {
      boss.facing = goes.facing;
    } else if (last.id === KIT.walks) {
      boss.x = goes.x;
    }

    paces = ON_THE_WAY.includes(last.id) ? paces + 1 : 0;
    expect(paces).toBeLessThan(PACES);
    if (!paces) {
      chosen.push(last.id);
    }
  }

  return chosen;
}

describe('what the Pressure King does next', () => {
  beforeEach(() => {
    Math.random = seededRandom(9);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  const own = (chosen) => chosen.filter((id) => skills.includes(id));

  it('is each of his five moves once before any comes again, crusher and harpoon first', () => {
    const five = own(choose(freshDuel(), 6)).slice(0, 5);
    expect(five.slice(0, 2)).toEqual(['kingCrusher', 'kingHarpoon']);
    expect([...five].sort()).toEqual([...skills].sort());
  });

  it('is never the same move twice in a row, over the end of a round too', () => {
    const many = own(choose(freshDuel(), 60));
    many.slice(1).forEach((id, i) => expect(id).not.toBe(many[i]));
  });

  it('is what comes of the one before, where one leads to another', () => {
    const { game, boss } = freshDuel();
    expect(nextMove(game, boss, done('kingDrillRun'))).toBe('kingStuck');
    expect(nextMove(game, boss, done('kingStuck'))).toBe(KIT.waits);
  });

  it('blows off once under half, and throws two harpoons for one after', () => {
    const chosen = choose(freshDuel({ health: 0.45 }), 24);
    expect(chosen[0]).toBe(KIT.phaseTwo.opener);
    expect(chosen.filter((id) => id === KIT.phaseTwo.opener)).toHaveLength(1);
    expect(chosen).toContain('kingTwoHarpoons');
    expect(chosen).not.toContain('kingHarpoon');
  });

  it('is the flood once he is weak, and not again for a long time', () => {
    const chosen = choose(freshDuel({ health: 0.2 }), 10);
    expect(chosen.slice(1, 3)).toEqual(['kingFlood', 'kingSpent']);
    expect(chosen.filter((id) => id === 'kingFlood')).toHaveLength(1);
  });

  it('is neither the flood nor the run where there is no ledge to get up on', () => {
    const chosen = choose(freshDuel({ health: 0.2, ledges: false }), 12);
    expect(chosen).not.toContain('kingFlood');
    expect(chosen).not.toContain('kingDrillRun');
    expect(new Set(chosen).size).toBe(5);
  });

  it('is to stand and breathe while every hero is down', () => {
    const { game, boss } = freshDuel({ health: 0.2 });
    game.player.state = 'ko';
    expect(nextMove(game, boss, done('kingDrillRun'))).toBe(KIT.waits);
  });

  it('is always from one of his three places', () => {
    const { game, boss } = freshDuel();
    for (let i = 0; i < 20; i++) {
      game.player.x = boss.duel.left + 20 + ((i * 97) % 340);
      choose({ game, boss }, 1);
      expect(standsOf(boss.duel)).toContain(boss.x);
    }
  });
});
