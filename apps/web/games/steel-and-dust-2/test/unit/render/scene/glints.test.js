import { describe, expect, it } from 'vitest';
import { drawGlints } from '../../../../src/render/scene/ambient/glints.js';

const colors = { glints: ['bright', 'dim', 'faint'] };
const stretch = { count: 8, drift: 1, left: 512, span: 34, top: 198, bottom: 204, seed: 512 };

// the columns of every light seen over some seconds
function columnsOf(effect, cameraX) {
  const columns = [];
  const painter = {
    use: () => painter,
    rect: (x) => columns.push(x) && painter,
  };
  for (let tick = 0; tick < 600; tick += 5) {
    drawGlints(painter, { effect, tick, cameraX, colors });
  }

  return columns;
}

describe('the lights on the water', () => {
  it('stay before the one thing they are the light of', () => {
    const columns = columnsOf({ ...stretch, stays: true }, 283);

    expect(columns.length).toBeGreaterThan(0);
    expect(Math.min(...columns)).toBeGreaterThan(512 - 283 - 10);
    expect(Math.max(...columns)).toBeLessThan(546 - 283 + 10);
    expect(columnsOf({ ...stretch, stays: true }, 900)).toEqual([]);
  });

  it('come round again where they are the whole water’s', () => {
    expect(columnsOf(stretch, 900).length).toBeGreaterThan(0);
  });
});
