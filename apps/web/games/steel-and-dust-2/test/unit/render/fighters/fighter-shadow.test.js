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

describe("a man's shadow", () => {
  const widthsOf = (x, shadowEnds) => {
    const rects = [];
    const context = { fillRect: (left, _, width) => rects.push([left, left + width]) };
    const man = { scale: 1, x, y: FLOOR };
    drawShadow(createPainter(context, null), man, { floor: FLOOR, shadowEnds });

    return rects[0];
  };
  // a step down at 320, a wall from 280
  const floorAt = (x) => {
    const beside = x < 280 ? FLOOR - 40 : FLOOR + 8;

    return x >= 280 && x < 320 ? FLOOR : beside;
  };

  it('goes as far to either side as it is wide', () => {
    expect(widthsOf(318)).toEqual([311, 325]);
    expect(widthsOf(300, floorAt)).toEqual([293, 307]);
  });

  it('ends where the ground under it does, on a road that asks for that', () => {
    expect(widthsOf(318, floorAt)).toEqual([311, 320]);
    expect(widthsOf(282, floorAt)).toEqual([280, 289]);
  });
});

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
