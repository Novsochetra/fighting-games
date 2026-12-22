import { describe, expect, it } from 'vitest';
import { markSpan } from '../../../../src/render/fighters/wader-mark.js';
import { yeakGame } from '../../../support/yeak-game.js';

// a pier over the paving from x = 60 to 100
const PIER = [
  [0, 0],
  [60, 0],
  [60, 32],
  [100, 32],
  [100, 0],
];

describe("the mark of a wader's blow", () => {
  it('ends at a stone that will take it, on the side where one stands', () => {
    const { game, boss } = yeakGame({ at: 190, hero: 130, ground: PIER });
    const [left, right] = markSpan(game.terrain, boss);

    expect(left).toBeGreaterThanOrEqual(100);
    expect(left).toBeLessThan(106);
    expect(right).toBe(boss.x + 240);
  });

  it('is as long as the blow on open paving', () => {
    const { game, boss } = yeakGame({ at: 190, hero: 130 });

    expect(markSpan(game.terrain, boss)).toEqual([boss.x - 240, boss.x + 240]);
  });
});
