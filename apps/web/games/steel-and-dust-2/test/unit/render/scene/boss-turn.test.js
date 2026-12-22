import { describe, expect, it } from 'vitest';
import { turnShare } from '../../../../src/render/scene/boss-turn.js';

function bossGame(hp, changes) {
  const boss = { kind: 'djinn', hp, maxHp: 100, ...changes };

  return { boss, fighters: [boss], tickCount: 100 };
}

describe("how far a road has come over to the second half of its boss's fight", () => {
  it('comes over in a second from when he turns, and stays there', () => {
    const game = bossGame(40);
    const shares = [100, 130, 160, 400].map((tickCount) => {
      game.tickCount = tickCount;

      return turnShare(game);
    });

    expect(shares).toEqual([0, 0.5, 1, 1]);
  });

  it('is nothing before that, with no boss, or once he rests', () => {
    expect(turnShare(bossGame(80))).toBe(0);
    expect(turnShare({ boss: null, fighters: [], tickCount: 9 })).toBe(0);

    const game = bossGame(40);
    turnShare(game);
    Object.assign(game, { tickCount: 200 });
    game.boss.resting = true;

    expect(turnShare(game)).toBe(0);
  });
});
