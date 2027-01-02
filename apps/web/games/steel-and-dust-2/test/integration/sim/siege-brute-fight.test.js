import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { createMemory, drive } from '../../../dev/tour/src/autopilot/drive.js';
import { SIEGE_BRUTE_KIT } from '../../../src/data/enemies/boss-kits/siege-brute.js';
import { CRUSH, END, HAMMER } from '../../../src/data/enemies/siege-brute-beats.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { heroesOf } from '../../../src/sim/coop/heroes.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { arena, duelWithSiegeBrute, heal } from '../../support/siege-brute-duel.js';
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

describe('the whole fight with the Siege Brute', () => {
  beforeEach(() => {
    Math.random = seededRandom(77);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('can be won by the autopilot, and goes through all he does', () => {
    const { ticks, seen } = fightItOut(duelWithSiegeBrute());
    expect(ticks).toBeGreaterThan(60 * 45);
    expect(ticks).toBeLessThan(LONGEST_FIGHT);
    const { rest, phaseTwo, ultimate } = SIEGE_BRUTE_KIT;
    for (const move of [rest, phaseTwo.opener, ultimate.move]) {
      expect(seen.has(move), move).toBe(true);
    }

    expect(seen.has(undefined)).toBe(false);
  });

  it('strikes both heroes of a run for two', () => {
    const game = duelWithSiegeBrute({ partner: 'ember' });
    const heroes = heroesOf(game);
    expect(heroes).toHaveLength(2);
    heal(game);
    game.boss.x = arena + 290;
    heroes.forEach((hero, i) => stand(game, hero, arena + 200 + i * 8));
    startMove(game, game.boss, 'siegeHammer');
    runTicks(game, HAMMER.lands + 4);
    heroes.forEach((hero) => expect(hero.hp).toBeLessThan(hero.maxHp));
  });

  it('leaps on the hero he does not look at, not between the two', () => {
    const game = duelWithSiegeBrute({ partner: 'ember' });
    const [near, far] = heroesOf(game);
    heal(game);
    game.boss.x = arena + 300;
    stand(game, near, arena + 260);
    stand(game, far, arena + 160);
    startMove(game, game.boss, 'siegeCrush');
    runTicks(game, CRUSH.lands + 1);
    expect(game.boss.x).toBe(arena + 160);
    expect(far.hp).toBeLessThan(far.maxHp);
  });

  it('fires shots that burst on the hero they strike', () => {
    const game = duelWithSiegeBrute();
    game.boss.x = arena + 300;
    stand(game, game.player, arena + 200);
    startMove(game, game.boss, 'siegeGun');
    let bursts = 0;
    for (let i = 0; i < 90; i++) {
      runTicks(game, 1);
      bursts += game.summons.filter(
        ({ sprite, time }) => sprite === 'siegeHit' && time === 1,
      ).length;
    }

    expect(bursts).toBeGreaterThan(0);
  });

  it('falls to the floor when he is beaten high in the air', () => {
    const game = duelWithSiegeBrute();
    const { boss } = game;
    boss.x = arena + 290;
    startMove(game, boss, 'siegeCrush');
    runTicks(game, CRUSH.gone - 4);
    boss.hp = 0;
    knockOut(game, boss, 1);

    const heights = [boss.duel.above];
    for (let i = 0; i < END.rest; i++) {
      runTicks(game, 1);
      heights.push(boss.duel.above);
    }

    const drops = heights.slice(1).map((above, i) => heights[i] - above);
    expect(heights[0]).toBeGreaterThan(80);
    expect(Math.max(...drops)).toBeLessThan(26);
    expect(heights.pop()).toBe(0);
  });

  it('ends with his lamps out on the floor of the court, then the loot', () => {
    const game = duelWithSiegeBrute();
    const { boss } = game;
    boss.hp = 0;
    knockOut(game, boss, 1);
    const words = [];
    for (let i = 0; i < END.rest + 300; i++) {
      runTicks(game, 1);
      heal(game);
      words.push(game.banner?.text);
    }

    expect(words).toContain('The siege is over');
    expect(boss.duel).toMatchObject({ pose: ['ko', 1], lit: 0 });
    expect(boss.yielding.phase).toBe('rest');
    expect(boss.removed).toBeFalsy();
    expect(game.projectiles.filter(({ side }) => side === 'enemy')).toEqual([]);
  });
});
