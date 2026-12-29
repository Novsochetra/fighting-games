import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { createMemory, drive } from '../../../dev/tour/src/autopilot/drive.js';
import { GRAVITY_WARDEN_KIT } from '../../../src/data/enemies/boss-kits/gravity-warden.js';
import { END, SUN, ZERO } from '../../../src/data/enemies/gravity-warden-beats.js';
import { weightNow } from '../../../src/sim/bosses/gravity-warden/weight.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { heroesOf } from '../../../src/sim/coop/heroes.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { court, duelWithGravityWarden, heal, playMove } from '../../support/gravity-warden-duel.js';
import { stand } from '../../support/ride-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { press, release, runTicks } from '../../support/test-game.js';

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

function beat(game) {
  game.boss.hp = 0;
  knockOut(game, game.boss, 1);
}

describe('the whole fight with the Gravity Warden', () => {
  beforeEach(() => {
    Math.random = seededRandom(77);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('can be won by the autopilot, and goes through all he does', () => {
    const { ticks, seen } = fightItOut(duelWithGravityWarden());
    expect(ticks).toBeGreaterThan(60 * 45);
    expect(ticks).toBeLessThan(LONGEST_FIGHT);
    const { rest, phaseTwo, ultimate } = GRAVITY_WARDEN_KIT;
    for (const move of [rest, phaseTwo.opener, ultimate.move]) {
      expect(seen.has(move), move).toBe(true);
    }

    expect(seen.has(undefined)).toBe(false);
  });

  it('calls no raiders, and no bats push the heroes', () => {
    const game = duelWithGravityWarden();
    const { player } = game;
    stand(game, player, court.left + 60);
    for (let i = 0; i < 1300; i++) {
      runTicks(game, 1);
      expect(game.fighters.filter(({ side }) => side === 'enemy')).toEqual([game.boss]);
    }

    expect(court.batStream.sky).toBe(true);
  });

  it('gets his own ball back in the chest from a hero who strikes it, and burns out at once', () => {
    const game = duelWithGravityWarden();
    const { boss } = game;
    const strikes = (tick) => {
      const inReach = tick > SUN.thrown + SUN.flies * 0.72 && tick % 8 === 0;
      (inReach ? press : release)(game, 'light');
    };
    const lost = playMove(game, 'wardenSun', {
      ticks: SUN.thrown + SUN.flies + 16,
      steer: strikes,
    });
    expect(lost).toBe(0);
    expect(boss.move.id).toBe('wardenStruck');
    expect(boss.hp).toBeLessThan(boss.maxHp - 20);
    expect(game.projectiles.some(({ kind }) => kind.startsWith('wardenSun'))).toBe(false);
  });

  it('strikes both heroes of a run for two, and throws the ball to the one he does not look at', () => {
    const game = duelWithGravityWarden({ partner: 'ember' });
    const heroes = heroesOf(game);
    expect(heroes).toHaveLength(2);
    heal(game);
    heroes.forEach((hero, i) => stand(game, hero, court.left + 90 + i * 8));
    startMove(game, game.boss, 'wardenHammer');
    runTicks(game, 53);
    heroes.forEach((hero) => expect(hero.hp).toBeLessThan(hero.maxHp));

    stand(game, heroes[0], game.boss.x - 40);
    stand(game, heroes[1], court.left + 40);
    startMove(game, game.boss, 'wardenSun');
    runTicks(game, SUN.thrown + 2);
    const ball = game.projectiles.find(({ kind }) => kind === 'wardenSun');
    const [near, far] = heroes.map(({ x }) => Math.abs(ball.to - x));
    expect(far).toBeLessThan(near);
  });

  it('ends with his rings on the floor and his last light gone out, then the loot', () => {
    const game = duelWithGravityWarden();
    const { boss } = game;
    beat(game);
    const words = [];
    let lit = 0;
    for (let i = 0; i < END.rest + 300; i++) {
      runTicks(game, 1);
      heal(game);
      words.push(game.banner?.text);
      lit += boss.duel.lastLight ? 1 : 0;
    }

    expect(words).toContain('The Warden is still');
    expect(boss.duel.pose).toEqual(['ko', 2]);
    expect(boss.duel.ring.pieces.every(({ lies }) => lies)).toBe(true);
    expect(lit).toBe(END.out - END.rolls);
    expect(boss.duel.lastLight).toBeNull();
    expect(boss.yielding.phase).toBe('rest');
    expect(boss.removed).toBeFalsy();
  });
});

describe('the weight of things in his ultimate', () => {
  const letGo = (game, ticks) => playMove(game, 'wardenZeroWeight', { ticks, offset: 60 });

  it('goes, comes back with each fall of the stones, and is as ever after', () => {
    const game = duelWithGravityWarden();
    letGo(game, ZERO.spins + 6);
    expect(weightNow(game)).toBeLessThan(0.5);
    expect(game.player.airborne).toBe(true);
    runTicks(game, ZERO.falls[0] - ZERO.spins);
    expect(weightNow(game)).toBeGreaterThan(1);
    runTicks(game, ZERO.heavy);
    expect(weightNow(game)).toBeLessThan(0.5);
    runTicks(game, ZERO.over);
    expect(weightNow(game)).toBe(1);
  });

  it('is back at once as he is beaten in the middle of it', () => {
    const game = duelWithGravityWarden();
    letGo(game, ZERO.spins + 30);
    beat(game);
    runTicks(game, 1);
    expect(weightNow(game)).toBe(1);
  });

  it('is back soon after the last hero falls', () => {
    const game = duelWithGravityWarden();
    letGo(game, ZERO.spins + 30);
    game.lives = 0;
    game.player.hp = 0;
    knockOut(game, game.player, 1);
    runTicks(game, 4);
    expect(weightNow(game)).toBe(1);
  });

  it('carries no hero out of the picture, however he jumps and dashes', () => {
    const game = duelWithGravityWarden();
    let highest = Infinity;
    const steer = (tick) => {
      (tick % 12 < 6 ? press : release)(game, tick % 36 < 24 ? 'jump' : 'dash');
      highest = Math.min(highest, game.player.y);
    };
    playMove(game, 'wardenZeroWeight', { ticks: ZERO.over, offset: 60, steer });
    expect(highest).toBeGreaterThan(40);
  });
});
