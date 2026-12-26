import { describe, expect, it } from 'vitest';
import { isLostInCrowd } from '../../../../src/render/fighters/lost-in-crowd.js';

const heroAt = (x, y = 136) => ({ x, y });
const snake = (pool = { sunk: 0 }) => ({ x: 137, facing: 1, pool });
const gameWith = (player, { partner = null, fighters = [] } = {}) => ({
  player,
  partner,
  fighters: [player, ...fighters],
});
const isLost = (x, pool) => {
  const hero = heroAt(x);

  return isLostInCrowd(gameWith(hero, { fighters: [snake(pool)] }), hero);
};

describe('a dark hero', () => {
  it('is lost before the body of a boss in the pools, and not beside it', () => {
    expect([60, 120, 150, 190].map((x) => isLost(x))).toEqual([false, true, true, false]);
  });

  it('is lost before its neck as well while it lies on the stones', () => {
    const lean = { isHeld: true };

    expect([190, 210].map((x) => isLost(x, { sunk: 0, lean }))).toEqual([true, false]);
  });

  it('is seen well while it is under the water', () => {
    expect(isLost(137, { sunk: 96 })).toBe(false);
  });

  it('is lost at one spot with another hero, both of them', () => {
    const [player, partner] = [heroAt(100), heroAt(106)];
    const game = gameWith(player, { partner });

    expect([player, partner].map((hero) => isLostInCrowd(game, hero))).toEqual([true, true]);
    partner.y -= 40;
    expect(isLostInCrowd(game, player)).toBe(false);
  });

  it('is seen well among raiders', () => {
    const hero = heroAt(100);

    expect(isLostInCrowd(gameWith(hero, { fighters: [{ x: 102, facing: 1 }] }), hero)).toBe(false);
  });
});
