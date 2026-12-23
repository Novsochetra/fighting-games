import { describe, expect, it } from 'vitest';
import { ENEMY_TYPES } from '../../../../src/data/enemies/enemy-types.js';
import { drawShadow } from '../../../../src/render/fighters/fighter-shadow.js';
import { createPainter } from '../../../../src/render/painter.js';

const FLOOR = 184;
const PLINTH = 160;

function shadowOf(fighter) {
  const rows = [];
  const context = {
    fillRect: (x, y, width) => rows.push({ y, width }),
  };
  drawShadow(createPainter(context, null), { scale: 1.5, ...fighter }, { floor: FLOOR });

  return rows;
}

const lionAt = (y, held) => ({ x: 226, y, def: ENEMY_TYPES.singhaMoss, ai: { held } });

describe("a guardian lion's shadow", () => {
  it('lies on the plinth it sits on, and leaves the floor in front of it in the light', () => {
    // its weight has pulled it down a little before it is held again
    const rows = shadowOf(lionAt(PLINTH + 0.3, { x: 226, y: PLINTH }));

    expect(rows.map(({ y }) => y)).toEqual([PLINTH - 1, PLINTH]);
  });

  it('is on the floor under it as it stands there or leaps', () => {
    const [ends, starts] = [FLOOR - 1, FLOOR + 4];

    for (const y of [FLOOR, PLINTH - 20]) {
      const rows = shadowOf(lionAt(y, { x: 100, y: PLINTH })).map((row) => row.y);
      expect(Math.min(...rows)).toBe(ends);
      expect(Math.max(...rows)).toBe(starts);
    }
  });
});
