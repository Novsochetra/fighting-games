import { describe, expect, it } from 'vitest';
import { drawCrackedFloor } from '../../../../src/render/ride/cracked-floor.js';

const spot = { x: 300, width: 80, floor: 168 };
const colors = { crack: 'crack', dust: 'dust' };

function drawn(tick, shaking = false) {
  const rects = [];
  let color = null;
  const painter = {
    alpha: () => painter,

    use: (used) => {
      color = used;

      return painter;
    },

    rect: (...args) => rects.push([color, ...args]) && painter,
  };

  drawCrackedFloor(painter, { spot, tick, colors, shaking });

  return rects;
}

const puffs = (rects) => rects.filter(([color, , y]) => color === 'dust' && y < spot.floor);

describe('a floor that will give way', () => {
  it('shows cracks across its paving and none past it', () => {
    const cracks = drawn(0).filter(([color]) => color === 'crack');

    expect(cracks.length).toBeGreaterThan(5);
    cracks.forEach(([, x, y]) => {
      expect(x).toBeGreaterThanOrEqual(spot.x);
      expect(x).toBeLessThan(spot.x + spot.width);
      expect(y).toBeGreaterThanOrEqual(spot.floor);
    });
  });

  it('puffs grit up out of its cracks, thicker once the heroes shake it', () => {
    const quiet = Array.from({ length: 46 }, (_, tick) => puffs(drawn(tick)).length);
    const shaking = Array.from({ length: 46 }, (_, tick) => puffs(drawn(tick, true)).length);
    const sum = (counts) => counts.reduce((total, count) => total + count, 0);

    expect(sum(quiet)).toBeGreaterThan(0);
    expect(sum(shaking)).toBeGreaterThan(sum(quiet));
  });
});
