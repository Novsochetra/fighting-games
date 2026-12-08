import { describe, expect, it } from 'vitest';
import {
  drawDropRings,
  drawGlintLine,
  drawWaderRings,
  ringDashes,
} from '../../../../src/render/scene/ambient/water-rings.js';

const recorder = () => {
  const rects = [];
  const painter = {
    rects,
    use: () => painter,
    alpha: () => painter,
    rect: (...args) => rects.push(args) && painter,
  };

  return painter;
};

describe('rings and light on still water', () => {
  it('spreads a ring outward as it grows, its sides on the surface row', () => {
    const young = ringDashes(100, 188, 0);
    const old = ringDashes(100, 188, 1);

    expect(old[0][0]).toBeLessThan(young[0][0]);
    expect(old[1][0]).toBeGreaterThan(young[1][0]);
    expect(young[0][1]).toBe(188);
    expect(young[2][1]).toBe(189);
  });

  it('keeps a puddle ring small', () => {
    const [left] = ringDashes(100, 180, 1, 6);

    expect(100 - left[0]).toBeLessThanOrEqual(9);
  });

  it('rings whoever wades in it, two rings at a time', () => {
    const painter = recorder();
    drawWaderRings(painter, { xs: [50], surface: 188, tick: 5, color: 'c' });

    expect(painter.rects).toHaveLength(6);
  });

  it('slides a line of light along the water and back', () => {
    const at = (tick) => {
      const painter = recorder();
      drawGlintLine(painter, { left: 0, width: 128, surface: 188, tick, color: 'g' });

      return painter.rects[0][0];
    };

    expect(at(0)).toBe(0);
    expect(at(130)).toBeGreaterThan(100);
    expect(at(260)).toBe(0);
  });

  it('rings a drip as it lands, then leaves the water still until the next', () => {
    const ringsAt = (tick) => {
      const painter = recorder();
      drawDropRings(painter, { xs: [40], surface: 180, tick, color: 'g', reach: 6 });

      return painter.rects.length;
    };

    expect(ringsAt(0)).toBe(3);
    expect(ringsAt(50)).toBe(0);
  });
});
