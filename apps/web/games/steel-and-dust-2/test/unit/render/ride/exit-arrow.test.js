import { describe, expect, it } from 'vitest';
import { drawExitArrow } from '../../../../src/render/ride/exit-arrow.js';

const colors = { core: 'light', arrow: 'gold', arrowEdge: 'edge' };

function arrow() {
  const rects = [];
  let color = null;
  const painter = {
    use: (next) => {
      color = next;

      return painter;
    },

    rect: (x, y, width, height) => {
      rects.push({ color, x, y, width, height });

      return painter;
    },
  };

  drawExitArrow(painter, { x: 100, width: 80, floor: 150, tick: 0, colors });

  return rects;
}

describe('the arrow over a way on', () => {
  it('is one outlined gold piece, with no glow laid round it', () => {
    const rects = arrow();

    expect(rects[0].color).toBe('edge');
    expect(new Set(rects.map(({ color }) => color))).toEqual(new Set(['edge', 'gold', 'light']));
  });

  it('stands centred over the deck, its tip well over the heads on it', () => {
    const rects = arrow();
    const left = Math.min(...rects.map(({ x }) => x));
    const right = Math.max(...rects.map(({ x, width }) => x + width));
    const tip = Math.max(...rects.map(({ y }) => y));

    expect(Math.abs((left + right) / 2 - 140)).toBeLessThanOrEqual(0.5);
    expect(tip).toBe(150 - 64 - 1);
  });
});
