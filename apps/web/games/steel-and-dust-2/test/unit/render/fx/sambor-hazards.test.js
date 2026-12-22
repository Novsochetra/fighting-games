import { describe, expect, it } from 'vitest';
import { drawGroundHazards, drawProjectiles } from '../../../../src/render/fx/hazards.js';
import { boundsOf, drawnRects, offGrid, recordingPainter } from './fx-recorder.js';

function rectsOf(draw, hazard) {
  const { painter, log } = recordingPainter();
  draw(painter, [hazard], null, {});

  return drawnRects(log);
}

const strongest = (rects) => Math.max(...rects.map(({ alpha }) => alpha));

describe("a lion's roar along the floor", () => {
  const roar = (time, direction = 1) =>
    rectsOf(drawProjectiles, { kind: 'roarWave', x: 200, y: 184, time, direction });

  it('bulges the way it runs and trails its rims behind it, whichever way that is', () => {
    const right = boundsOf(roar(0));
    const left = boundsOf(roar(0, -1));

    expect(right.right - 200).toBeGreaterThan(0);
    expect(200 - right.left).toBeGreaterThan(right.right - 200);
    expect(200 - left.left).toBe(right.right - 200);
    expect(left.right - 200).toBe(200 - right.left);
  });

  it('is dimmer as it dies away, never gone while it still strikes', () => {
    expect(strongest(roar(110))).toBeLessThan(strongest(roar(0)));
    expect(strongest(roar(400))).toBeGreaterThan(0);
  });

  it("keeps to the screen's pixels", () => {
    expect(offGrid(roar(7))).toEqual([]);
  });
});

describe('the shadow of a lion on its ledge', () => {
  const shadow = (time) => ({ kind: 'perchShadow', x: 200, y: 184, time });

  it('gathers and darkens on the floor as the lion makes ready', () => {
    const [early, late] = [0, 60].map((time) => rectsOf(drawGroundHazards, shadow(time)));

    expect(boundsOf(late).left).toBeLessThan(boundsOf(early).left);
    expect(strongest(late)).toBeGreaterThan(strongest(early));
  });

  it('lies under the fighters, not over them', () => {
    expect(rectsOf(drawProjectiles, shadow(60))).toEqual([]);
  });
});
