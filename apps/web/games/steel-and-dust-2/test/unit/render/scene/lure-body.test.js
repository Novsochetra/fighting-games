import { describe, expect, it } from 'vitest';
import { batSpots } from '../../../../src/render/scene/lure-body.js';

const HALF_MINUTE = Array.from({ length: 1800 }, (_, time) => time);

describe('the two bats that follow her', () => {
  it('never meet, whichever way she goes or turns', () => {
    for (const heading of [-1.4, -0.2, 0, 0.6, 1.4]) {
      for (const time of HALF_MINUTE) {
        const [near, far] = batSpots({ trail: [{ x: 200, y: 140 }], time, heading });

        expect(far.x - near.x).toBeGreaterThanOrEqual(14);
        expect(far.y - near.y).toBeGreaterThanOrEqual(6);
      }
    }
  });

  it('never hold their wings the same way', () => {
    for (const time of HALF_MINUTE) {
      const [near, far] = batSpots({ trail: [{ x: 200, y: 140 }], time, heading: 1 });

      expect((far.frame - near.frame + 6) % 6).toBe(2);
    }
  });
});
