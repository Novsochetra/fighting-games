import { describe, expect, it } from 'vitest';
import { rectsOf } from './ambient-recorder.js';

const smoke = { kind: 'smoke', plane: 'back', drift: 1, emitters: [{ x: 200, y: 150 }] };
const middle = (rects) => rects.reduce((sum, rect) => sum + rect.x, 0) / rects.length;

describe('ambient smoke', () => {
  it('drifts to the right, or to the left where the wind leans it', () => {
    const right = middle(rectsOf(smoke, { tick: 120, cameraX: 0 }));
    const left = middle(rectsOf({ ...smoke, lean: -1 }, { tick: 120, cameraX: 0 }));

    expect(right).toBeGreaterThan(200);
    expect(left).toBeLessThan(200);
  });
});
