import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { RIVER_CREW } from '../../../src/data/missions/specs/25-neak-pean-crew.js';
import { seededRandom } from '../../support/seeded-random.js';
import { standing, step } from '../../support/river-crew.js';

const originalRandom = Math.random;

beforeEach(() => {
  Math.random = seededRandom(2612);
});

afterEach(() => {
  Math.random = originalRandom;
});

function longestWait(game, raider, ticks) {
  let wait = 0;
  let longest = 0;
  step(game, ticks, () => {
    wait = raider.state === 'attack' ? 0 : wait + 1;
    longest = Math.max(longest, wait);
  });

  return longest;
}

describe('a Prow Bearer who is the last of his wave', () => {
  const HERO = 900;

  it('swings again and again, and never waits long between', () => {
    const { game, putAt } = standing('causeway', HERO);
    const prow = putAt('prow', HERO + 40);

    // the turn of his body comes on top of it
    expect(longestWait(game, prow, 900)).toBeLessThan(RIVER_CREW.lastWaits + 60);
  });

  it('does not back off behind his board from a hero who walks up to him', () => {
    const { game, putAt } = standing('causeway', HERO);
    const prow = putAt('prow', HERO + 24);
    prow.facing = -1;
    const from = prow.x;
    step(game, RIVER_CREW.lastWaits - 2, () => {
      prow.ai.cooldown = 99;
    });

    expect(Math.abs(prow.x - from)).toBeLessThan(6);
  });

  it('bides his time as others do while one of them still stands', () => {
    const { game, putAt } = standing('causeway', HERO);
    const prow = putAt('prow', HERO + 40);
    const poler = putAt('poler', HERO - 60);
    prow.ai.cooldown = 200;
    step(game, 1);

    expect(poler.state).not.toBe('ko');
    expect(prow.ai.cooldown).toBeGreaterThan(RIVER_CREW.lastWaits);
  });
});
