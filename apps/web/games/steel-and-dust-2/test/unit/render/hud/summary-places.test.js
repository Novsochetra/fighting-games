import { describe, expect, it } from 'vitest';
import { clearLayout } from '../../../../src/render/hud/clear-layout.js';
import { countWidth, summaryPlaces } from '../../../../src/render/hud/summary-places.js';

const ROW = { right: 383, y: 46, height: 19, inRow: true };
const textsOf = (values) => values.map((value, i) => (i < 3 ? String(value) : `+${value}`));

describe('the loot of a road in one row', () => {
  it.each([[[4, 1, 0, 14]], [[62, 12, 9, 182]], [[0, 0, 0, 0]]])(
    'stands side by side in a panel as long as it is: %j',
    (values) => {
      const { box, spots, labelAt } = summaryPlaces(ROW, values);
      const spans = textsOf(values).map((text, i) => {
        const half = countWidth(text) / 2;

        return { left: spots[i].x - half, right: spots[i].x + half };
      });

      expect(box.x + box.width).toBe(383);
      expect(labelAt.x).toBeGreaterThan(box.x);
      expect(spans[0].left).toBeGreaterThan(labelAt.x + 15);
      spans.slice(1).forEach(({ left }, i) => expect(left - spans[i].right).toBeGreaterThan(4));
      expect(box.x + box.width - spans.at(-1).right).toBeCloseTo(labelAt.x - box.x);
    },
  );

  it('stands over its take in the middle of the screen on every other road', () => {
    const { box, spots, labelAt } = summaryPlaces(clearLayout({}).summary, [4, 1, 0, 14]);

    expect(box).toMatchObject({ x: 88, y: 121, width: 208 });
    expect(spots).toEqual([
      { x: 128, y: 130 },
      { x: 192, y: 130 },
      { x: 256, y: 130 },
      { x: 192, y: 158 },
    ]);
    expect(labelAt).toBeUndefined();
  });
});
