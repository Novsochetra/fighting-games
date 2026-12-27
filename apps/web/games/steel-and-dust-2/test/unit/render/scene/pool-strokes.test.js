import { describe, expect, it } from 'vitest';
import { drawPoolStrokes } from '../../../../src/render/scene/pool-strokes.js';

const COLORS = { body: 'water', line: 'pale', strokes: ['copper', 'sage', 'deep'] };
const SPAN = { from: 100, to: 400, level: 198 };

function strokesAt(tick, cameraX = 60) {
  const rects = [];
  const painter = {
    alpha: () => painter,

    use(color) {
      painter.color = color;

      return painter;
    },

    rect(x, y, width, height) {
      rects.push({ color: painter.color, x, y, width, height });

      return painter;
    },
  };
  drawPoolStrokes(painter, SPAN, { colors: COLORS, tick, cameraX });

  return rects;
}

describe('still water in a pool', () => {
  it('keeps every stroke and its lapping edge inside the pool', () => {
    for (const tick of [0, 500, 5000]) {
      for (const { x, y, width } of strokesAt(tick)) {
        expect(x).toBeGreaterThanOrEqual(SPAN.from);
        expect(x + width).toBeLessThanOrEqual(SPAN.to);
        expect(y).toBeGreaterThanOrEqual(SPAN.level - 5);
        expect(y).toBeLessThan(216);
      }
    }
  });

  it('moves, and never steps as the camera goes along it', () => {
    const seen = ({ x, width }) => x > 160 && x + width < 400;
    expect(strokesAt(900)).not.toEqual(strokesAt(0));
    expect(strokesAt(0, 100).filter(seen)).toEqual(strokesAt(0, 60).filter(seen));
  });

  it('stands uneven on the stone, with no ruled line along its edge', () => {
    const edge = strokesAt(0).filter(({ y }) => y <= SPAN.level);
    const rowsOf = (color) => new Set(edge.filter((one) => one.color === color).map(({ y }) => y));
    expect(Math.max(...edge.map(({ width }) => width))).toBeLessThan(30);
    expect(rowsOf('pale').size).toBeGreaterThan(1);
    expect(rowsOf('water').size).toBeGreaterThan(1);
  });

  it("lays the sky's light far off and the dark near", () => {
    const strokes = strokesAt(0).filter(({ y }) => y > SPAN.level);
    const rowsOf = (color) => strokes.filter((one) => one.color === color).map(({ y }) => y);
    expect(Math.max(...rowsOf('copper'))).toBeLessThan(Math.max(...rowsOf('deep')));
  });
});
