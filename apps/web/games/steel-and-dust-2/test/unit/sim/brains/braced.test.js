import { describe, expect, it } from 'vitest';
import { standBraced } from '../../../../src/sim/brains/enemy/braced.js';
import { standing, step } from '../../../support/river-crew.js';

const HERO = 406;
const LEDGE = 523;

function lookout() {
  const { game, putAt } = standing('edge', HERO);
  const raider = putAt('prow', LEDGE);
  Object.assign(raider.ai, { braces: 120 });

  return { game, raider };
}

describe('the first board bearer on a ledge over the hero', () => {
  it('leaps down within a second and a half and stands behind his board only briefly', () => {
    const { game, raider } = lookout();
    let leftAt = null;
    let longest = 0;

    step(game, 200, (tick) => {
      leftAt ??= raider.airborne ? tick : null;
      longest = raider.ai.leapt ? Math.max(longest, raider.ai.braces) : 0;
    });

    expect(leftAt).toBeLessThan(90);
    expect(raider.y).toBeGreaterThan(120);
    expect(raider.ai).toMatchObject({ leapt: true, braced: true });
    expect(longest).toBeLessThanOrEqual(30);
  });

  it('walks up to a hero on his own stones, with no leap', () => {
    const { game, raider } = lookout();
    Object.assign(game.player, { x: raider.x - 90, y: raider.y });

    expect(standBraced(game, raider, 90)).toBe(true);
    expect(raider.ai).toMatchObject({ braced: true, braces: 119 });
    expect(raider.airborne).toBe(false);
  });
});
