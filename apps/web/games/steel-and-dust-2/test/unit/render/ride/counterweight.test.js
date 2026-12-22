import { describe, expect, it } from 'vitest';
import { counterweightTop, drawCounterweight } from '../../../../src/render/ride/counterweight.js';

const weight = { x: 300, width: 18, height: 32, during: [0.2, 0.6] };
const colors = { rope: 'r', ropeEdge: 'e', wash: 'w', crack: 'c', dust: 'd' };

function rectsDrawn(progress) {
  const rects = [];
  const painter = {
    alpha: () => painter,
    use: () => painter,
    rect: (...args) => rects.push(args) && painter,
  };

  drawCounterweight(painter, { art: { counterweight: weight }, progress, colors });

  return rects;
}

describe("a lift's counterweight passing the heroes", () => {
  it('rises from under the screen to over it across its share of the ride', () => {
    expect(counterweightTop(weight, 0.2)).toBe(216);
    expect(counterweightTop(weight, 0.4)).toBeLessThan(216);
    expect(counterweightTop(weight, 0.6)).toBeLessThan(-32);
  });

  it('is drawn only while it passes', () => {
    expect(rectsDrawn(0.1)).toEqual([]);
    expect(rectsDrawn(0.4).length).toBeGreaterThan(0);
    expect(rectsDrawn(0.7)).toEqual([]);
  });
});
