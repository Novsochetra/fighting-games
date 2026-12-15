import { describe, expect, it } from 'vitest';
import { drawPoolRipples } from '../../../../src/render/scene/pool-ripples.js';

const span = { from: 100, to: 180, level: 190 };

function ripplesAt(tick) {
  const rects = [];
  const painter = {
    use: () => painter,
    alpha: () => painter,
    rect: (...args) => rects.push(args) && painter,
  };

  drawPoolRipples(painter, span, { tick, color: 'line' });

  return rects;
}

describe("a moving pool's ripples", () => {
  it('lie inside the gap, under its line and on the screen', () => {
    const rects = ripplesAt(40);

    expect(rects.length).toBeGreaterThan(0);
    rects.forEach(([x, y, width]) => {
      expect(x).toBeGreaterThanOrEqual(span.from);
      expect(x + width).toBeLessThanOrEqual(span.to);
      expect(y).toBeGreaterThan(span.level);
      expect(y).toBeLessThan(216);
    });
  });

  it('drift along as the ticks go by', () => {
    expect(ripplesAt(0)).not.toEqual(ripplesAt(60));
  });
});
