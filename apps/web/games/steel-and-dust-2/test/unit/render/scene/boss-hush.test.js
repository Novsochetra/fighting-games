import { describe, expect, it } from 'vitest';
import { hushAir, hushShare } from '../../../../src/render/scene/boss-hush.js';

const GUSTS = { kind: 'seaTrails', hushes: true, trails: [{ sprite: 'gust' }] };
const LEAVES = { kind: 'leaves' };
const ULTIMATE = { bossUltimate: true, startup: 72, active: 20 };

function fightAt(tickCount, changes = {}) {
  const boss = { state: 'idle', ai: {}, ...changes };

  return { boss, fighters: [boss], tickCount };
}

const loosing = { state: 'attack', move: ULTIMATE, moveTime: 0 };

function sharesOver(game, ticks) {
  return ticks.map((tickCount) => {
    game.tickCount = tickCount;

    return hushShare(game);
  });
}

describe("the wind's hush over a boss's ultimate", () => {
  it('drops in a third of a second as it starts, and gets up again after it', () => {
    const game = fightAt(100);
    expect(hushShare(game)).toBe(0);

    Object.assign(game.boss, loosing);
    expect(sharesOver(game, [110, 120, 150])).toEqual([0.5, 1, 1]);

    game.boss.state = 'idle';
    expect(sharesOver(game, [160, 170, 200])).toEqual([0.5, 0, 0]);
  });

  it("lasts as long as a pair's trial does, move after move", () => {
    const game = fightAt(100, { ai: { pair: { order: { kind: 'trial' } } } });

    expect(sharesOver(game, [100, 700])).toEqual([1, 1]);
  });

  it('starts over with a run whose ticks start over', () => {
    const game = fightAt(500, loosing);
    hushShare(game);
    game.boss.state = 'idle';

    expect(sharesOver(game, [3])).toEqual([0]);
  });

  it('thins the gusts and then leaves them out, and touches nothing else', () => {
    const game = fightAt(100);
    expect(hushAir([GUSTS, LEAVES], game)).toEqual([GUSTS, LEAVES]);

    Object.assign(game, { tickCount: 105 });
    Object.assign(game.boss, loosing);
    const [thinned, leaves] = hushAir([GUSTS, LEAVES], game);
    expect(thinned.trails[0].alpha).toBeCloseTo(0.75);
    expect(leaves).toBe(LEAVES);

    game.tickCount = 130;
    expect(hushAir([GUSTS, LEAVES], game)).toEqual([LEAVES]);
  });
});
