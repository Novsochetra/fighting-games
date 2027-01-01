import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { createMemory, drive } from '../../../dev/tour/src/autopilot/drive.js';
import { SIGNAL_TYRANT_KIT } from '../../../src/data/enemies/boss-kits/signal-tyrant.js';
import { END, RAKE } from '../../../src/data/enemies/signal-tyrant-beats.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { heroesOf } from '../../../src/sim/coop/heroes.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { arena, duelWithSignalTyrant, heal } from '../../support/signal-tyrant-duel.js';
import { stand } from '../../support/ride-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const LONGEST_FIGHT = 60 * 180;

// the tour's own pilot, who dodges nothing, fights him to the end
function fightItOut(game) {
  const { boss } = game;
  const memory = createMemory();
  const seen = new Set();
  let ticks = 0;
  while (boss.state !== 'ko' && ticks < LONGEST_FIGHT) {
    drive(game, memory, { quickFights: false });
    runTicks(game, 1);
    heal(game);
    ticks++;
    seen.add(boss.state === 'ko' ? 'beaten' : boss.move?.id);
  }

  return { ticks, seen };
}

describe('the whole fight with the Signal Tyrant', () => {
  beforeEach(() => {
    Math.random = seededRandom(77);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('can be won by the autopilot, and goes through all he does', () => {
    const { ticks, seen } = fightItOut(duelWithSignalTyrant());
    expect(ticks).toBeGreaterThan(60 * 45);
    expect(ticks).toBeLessThan(LONGEST_FIGHT);
    const { rest, phaseTwo, ultimate } = SIGNAL_TYRANT_KIT;
    for (const move of [rest, phaseTwo.opener, ultimate.move]) {
      expect(seen.has(move), move).toBe(true);
    }

    expect(seen.has(undefined)).toBe(false);
  });

  it('strikes both heroes of a run for two', () => {
    const game = duelWithSignalTyrant({ partner: 'ember' });
    const heroes = heroesOf(game);
    expect(heroes).toHaveLength(2);
    heal(game);
    game.boss.x = arena + 120;
    heroes.forEach((hero, i) => stand(game, hero, arena + 230 + i * 8));
    startMove(game, game.boss, 'tyrantRake');
    runTicks(game, RAKE.lands + 4);
    heroes.forEach((hero) => expect(hero.hp).toBeLessThan(hero.maxHp));
  });

  it('ends with his lamps out, his ship silent and the keeper stone again, then the loot', () => {
    const game = duelWithSignalTyrant();
    const { boss } = game;
    boss.hp = 0;
    knockOut(game, boss, 1);
    const words = [];
    for (let i = 0; i < END.rest + 300; i++) {
      runTicks(game, 1);
      heal(game);
      words.push(game.banner?.text);
    }

    expect(words).toContain('The signal is silent');
    expect(boss.duel).toMatchObject({ pose: ['ko', 1], lit: 0, eyes: 0, silent: true });
    expect(boss.yielding.phase).toBe('rest');
    expect(boss.removed).toBeFalsy();
    expect(game.projectiles.filter(({ side }) => side === 'enemy')).toEqual([]);
  });
});
