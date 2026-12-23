import { afterEach, describe, expect, it } from 'vitest';
import { bossHpOn } from '../../../src/data/boss-toughness.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { COURT, SANCTUARY, apCourt } from '../../support/ap-court.js';
import { createApHero } from '../../support/ap-hero.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const LONGEST = 180 * 60;
const SEEDS = [1, 2, 3, 4, 5];
const OWN_ROAD = MISSIONS.findIndex(({ boss }) => boss === 'ap');
const HP = bossHpOn(Math.max(OWN_ROAD, 20), ENEMY_TYPES.ap.hp);

let leave = () => {};
afterEach(() => {
  Math.random = originalRandom;
  leave();
});

function fight({ seed, partner = null, at = 100, court = COURT, ...manner }) {
  Math.random = seededRandom(seed);
  const setting = apCourt({ at, partner, court });
  ({ leave } = setting);
  const { game, zone } = setting;
  const hands = [createApHero(game, zone, manner)];
  if (partner) {
    hands.push(createApHero(game, zone, { ...manner, hero: game.partner }));
  }

  const step = () => {
    hands.forEach((hand) => hand());
    runTicks(game, 1);
  };
  while (!game.boss?.shown) {
    step();
  }

  Object.assign(game.boss, { hp: HP, maxHp: HP, hpLag: HP });
  let ticks = 0;
  while (ticks++ < LONGEST && game.boss.state !== 'ko' && game.mode === 'play') {
    step();
  }

  leave();

  return { won: game.boss.state === 'ko', lost: game.mode === 'over', seconds: ticks / 60 };
}

const meanSeconds = (fights) =>
  fights.reduce((sum, { seconds }) => sum + seconds, 0) / fights.length;

describe('a duel with the Ap', () => {
  it.each([
    ['the court of these tests', COURT],
    ['her own', SANCTUARY],
  ])('is won in about a minute on %s by a hero who reads her light', (_name, court) => {
    const fights = SEEDS.map((seed) => fight({ seed, court }));
    expect(fights.map(({ won }) => won)).toEqual(SEEDS.map(() => true));

    const mean = meanSeconds(fights);
    expect(mean).toBeGreaterThan(50);
    expect(mean).toBeLessThan(90);
    expect(Math.max(...fights.map(({ seconds }) => seconds))).toBeLessThan(100);
  });

  it('takes longer without thorns to put between them, and can still be won', () => {
    const fights = SEEDS.map((seed) => fight({ seed, court: { ...COURT, fences: [] } }));
    expect(fights.map(({ won }) => won)).toEqual(SEEDS.map(() => true));
    expect(meanSeconds(fights)).toBeGreaterThan(70);
  });

  it.each([20, 64, 130, 192, 250, 320, 360])('is lost by one who stands still at %i', (at) => {
    expect(fight({ seed: 3, at, reads: false, strikes: false }).lost).toBe(true);

    // one who strikes back wins now and then, by luck
    const lost = [1, 2, 3].filter((seed) => fight({ seed, at, reads: false }).lost);
    expect(lost.length).toBeGreaterThanOrEqual(2);
  });

  // the thorns under the lintels are a good place to hide, but not for ever
  it.each([64, 130, 192, 250, 320])('is lost by one who hides at %i on her own court', (at) => {
    const hides = { seed: 3, at, court: SANCTUARY, reads: false, strikes: false };
    expect(fight(hides).lost).toBe(true);
  });

  it('is won by two together, sooner than by one', () => {
    const pair = fight({ seed: 2, partner: 'ember' });
    expect(pair.won).toBe(true);
    expect(pair.seconds).toBeLessThan(fight({ seed: 2 }).seconds);
  });
});
