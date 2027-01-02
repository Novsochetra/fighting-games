import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { PRISM_HUNTER_KIT as KIT } from '../../../src/data/enemies/boss-kits/prism-hunter.js';
import { END } from '../../../src/data/enemies/prism-hunter-beats.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { heroesOf } from '../../../src/sim/coop/heroes.js';
import { playBySigns } from '../../support/prism-hunter-bot.js';
import {
  at,
  duelWithPrismHunter,
  FLOOR,
  heal,
  LEDGE_UP,
  playMove,
  runUntil,
  WIDE,
} from '../../support/prism-hunter-duel.js';
import { stand } from '../../support/ride-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const SECOND = 60;
const LONGEST_FIGHT = SECOND * 240;
const ENDS_WITHIN = 2400;
const EDGE = 40;

const isOnFloor = ({ x }) => x > at(0) && x < at(WIDE);

function fightItOut(game) {
  const { boss } = game;
  const heroes = heroesOf(game);
  const seen = new Set();
  const strays = [];
  let ticks = 0;
  for (; boss.state !== 'ko' && ticks < LONGEST_FIGHT; ticks++) {
    heroes.forEach((hero) => playBySigns(game, ticks, hero));
    runTicks(game, 1);
    seen.add(boss.move?.id);
    const isAstray = boss.x < at(EDGE) || boss.x > at(WIDE - EDGE) || !heroes.every(isOnFloor);
    strays.push(...(isAstray ? [ticks] : []));
  }

  return { ticks, seen, strays };
}

function beat(game) {
  game.boss.hp = 0;
  knockOut(game, game.boss, 1);
}

describe('the whole fight with the Prism Hunter', () => {
  beforeEach(() => {
    Math.random = seededRandom(77);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it.each([[null], ['ember']])(
    'is won by who goes by the signs, on one life, and shows all he does (partner: %s)',
    (partner) => {
      const game = duelWithPrismHunter({ partner });
      const { ticks, seen, strays } = fightItOut(game);
      expect(game.boss.state).toBe('ko');
      heroesOf(game).forEach((hero) => expect(hero.hp).toBeGreaterThan(0));
      expect(ticks).toBeGreaterThan(SECOND * 45);
      expect(ticks).toBeLessThan(SECOND * 180);
      expect(strays).toEqual([]);

      const { skills, rest, phaseTwo, ultimate } = KIT;
      const moves = [...skills.map(({ move }) => move), rest, phaseTwo.opener, ultimate.move];
      moves.forEach((move) => expect(seen.has(move), move).toBe(true));
    },
  );

  it('is lost by one who stands still', () => {
    const game = duelWithPrismHunter();
    const { player, boss } = game;
    runUntil(game, () => player.state === 'ko', LONGEST_FIGHT);
    expect(boss.hp).toBe(boss.maxHp);
  });

  it.each([60, 324])('is lost by one who never leaves a ledge (at %i)', (x) => {
    const game = duelWithPrismHunter();
    const { player } = game;
    const isLost = () => {
      if (player.state === 'idle') {
        Object.assign(player, { x: at(x), y: FLOOR - LEDGE_UP, airborne: false, vy: 0 });
      }

      return player.state === 'ko';
    };

    runUntil(game, isLost, LONGEST_FIGHT / 3);
  });

  it('is harder on two, and calls no raiders', () => {
    const alone = duelWithPrismHunter();
    const both = duelWithPrismHunter({ partner: 'ember' });
    expect(both.boss.maxHp).toBe(Math.round(alone.boss.maxHp * KIT.hpForTwo));
    for (let i = 0; i < 1300; i++) {
      runTicks(alone, 1);
      heal(alone);
      expect(alone.fighters.filter(({ side }) => side === 'enemy')).toEqual([alone.boss]);
    }
  });
});

describe('the end of the Prism Hunter', () => {
  it('is to lose his mirrors and his plates, his ship dark and the first stars out', () => {
    const game = duelWithPrismHunter();
    const { boss } = game;
    beat(game);
    const words = new Set();
    runUntil(game, () => {
      words.add(game.banner?.text);

      return boss.yielding.phase === 'rest';
    });

    expect(words).toContain('The hunter sleeps for good');
    expect(boss.duel).toMatchObject({ pose: ['ko', 0], shipLight: 0, stars: 1 });
    expect(boss.duel.mirrors.every(({ state }) => state === 'gone')).toBe(true);
    expect(boss.duel.plates).toHaveLength(3);
    expect(boss.removed).toBeFalsy();
  });

  it('lets go of his cage and of all that is in the air', () => {
    const game = duelWithPrismHunter();
    playMove(game, 'hunterDarts', { ticks: 60, hero: 192 });
    beat(game);
    heal(game);
    runTicks(game, 4);
    expect(game.projectiles.filter(({ side }) => side === 'enemy')).toEqual([]);
    expect(game.boss.duel.cage).toBe(null);
  });

  it.each([12, 92, 192, 292, WIDE - 12])('ends the mission with the hero at %i', (x) => {
    const game = duelWithPrismHunter();
    stand(game, game.player, at(x));
    beat(game);
    const ticks = runUntil(game, () => game.clearTime > 0, ENDS_WITHIN);
    expect(ticks).toBeGreaterThan(END.loot);
  });
});
