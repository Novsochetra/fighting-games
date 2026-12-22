import { describe, expect, it } from 'vitest';
import { drawGhostLights, ghostAt } from '../../../../src/render/scene/ambient/ghost-lights.js';
import { HEATH_GHOSTS } from '../../../../src/data/backdrops/bokor-lights.js';

describe("the Heath's ghost lights", () => {
  it('wander slowly round their homes, a few pixels a second at most', () => {
    const light = { x: 200, y: 120 };
    const now = ghostAt(light, { tick: 100, cameraX: 0, index: 0 });
    const soon = ghostAt(light, { tick: 160, cameraX: 0, index: 0 });

    expect(Math.abs(now.x - 200)).toBeLessThanOrEqual(6);
    expect(Math.abs(soon.x - now.x)).toBeLessThanOrEqual(4);
    expect(now.glow).toBeGreaterThan(0);
  });

  it('slide slower than the fight when they are far off', () => {
    const far = { x: 200, y: 120, drift: 0.4 };

    expect(ghostAt(far, { tick: 0, cameraX: 100, index: 0 }).x).toBeGreaterThan(140);
  });

  it('keeps two or three far off between rows 90 and 150, and one over the jar by the stream', () => {
    const far = HEATH_GHOSTS.lights.filter((light) => light.drift < 1);

    expect(far.every(({ y }) => y >= 90 && y <= 150)).toBe(true);
    expect(HEATH_GHOSTS.lights.some((light) => light.drift === undefined && light.x === 440)).toBe(
      true,
    );
  });

  it('draws a 3 px core with a glow round it for each', () => {
    const rects = [];
    const painter = {
      use: () => painter,
      alpha: () => painter,
      rect: (...args) => rects.push(args) && painter,
    };
    drawGhostLights(painter, {
      effect: { lights: [{ x: 50, y: 100 }] },
      tick: 0,
      cameraX: 0,
      colors: { ghostLights: ['c', 'g', 'h'] },
    });

    expect(rects.some(([, , width, height]) => width === 3 && height === 3)).toBe(true);
    expect(rects.some(([, , width]) => width === 7)).toBe(true);
  });
});
