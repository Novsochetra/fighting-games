import { describe, expect, it } from 'vitest';
import { coneMoteAt, drawConeMotes } from '../../../../src/render/scene/ambient/cone-motes.js';
import { CELLAR_CONE_MOTES } from '../../../../src/data/backdrops/bokor-lights.js';

const cone = { x: 200, top: 40, bottom: 160, width: 56 };

describe('motes in a cone of daylight', () => {
  it('stay inside the cone, narrower toward the hole it falls from', () => {
    for (let tick = 0; tick < 600; tick += 37) {
      for (let i = 0; i < 9; i++) {
        const mote = coneMoteAt(cone, { i, tick, cameraX: 0 });
        const share = (mote.y - cone.top) / (cone.bottom - cone.top);
        const half = (cone.width / 2) * (0.3 + 0.7 * share);

        expect(mote.y).toBeGreaterThanOrEqual(cone.top);
        expect(mote.y).toBeLessThanOrEqual(cone.bottom);
        expect(Math.abs(mote.x - cone.x)).toBeLessThanOrEqual(half + 1);
      }
    }
  });

  it('drift slowly, a few pixels a second at most', () => {
    const now = coneMoteAt(cone, { i: 3, tick: 100, cameraX: 0 });
    const soon = coneMoteAt(cone, { i: 3, tick: 130, cameraX: 0 });

    expect(Math.abs(soon.y - now.y)).toBeLessThanOrEqual(3);
  });

  it('turn in each of the Cellars three cones, each over its floor', () => {
    expect(CELLAR_CONE_MOTES.cones.map(({ x }) => x)).toEqual([40, 304, 824]);
    expect(CELLAR_CONE_MOTES.cones.every(({ top, bottom }) => top < bottom)).toBe(true);
  });

  it('draws one-pixel motes only', () => {
    const rects = [];
    const painter = {
      use: () => painter,
      alpha: () => painter,
      rect: (...args) => rects.push(args) && painter,
    };
    drawConeMotes(painter, {
      effect: { cones: [cone] },
      tick: 50,
      cameraX: 0,
      colors: { mote: 'm' },
    });

    expect(rects.length).toBeGreaterThan(0);
    expect(rects.every(([, , width, height]) => width === 1 && height === 1)).toBe(true);
  });
});
