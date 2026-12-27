import { describe, expect, it } from 'vitest';
import { coneSpan } from '../../../../src/render/lights/cones.js';
import { drawWash } from '../../../../src/render/lights/washes.js';

function recordingPainter() {
  const rects = [];
  const painter = {
    context: { globalCompositeOperation: 'source-over' },
    use: () => painter,

    alpha: (value) => {
      painter.current = value;

      return painter;
    },

    rect: (x, y, width, height) => {
      const blend = painter.context.globalCompositeOperation;
      rects.push({ x, y, width, height, alpha: painter.current, blend });

      return painter;
    },
  };

  return { painter, rects };
}

const cone = { x: 200, top: 40, floor: 184, topWidth: 40, floorWidth: 64 };

describe('the light laid on a zone', () => {
  it('slants a cone down and widens it to its floor', () => {
    const top = coneSpan(cone, 40);
    const foot = coneSpan(cone, 184);

    expect(foot.right - foot.left).toBeGreaterThan(top.right - top.left);
    expect(foot.left + foot.right).toBeGreaterThan(top.left + top.right);
  });

  it('lays the dark everywhere but where a cone falls', () => {
    const { painter, rects } = recordingPainter();
    const wash = { from: 0, to: 384, top: 100, bottom: 104, alpha: 0.28, cut: true };

    drawWash(painter, { wash, color: 'dark', cones: [cone], cameraX: 0, lit: false });

    const { left, right } = coneSpan(cone, 102);
    expect(rects.some((rect) => rect.x < right && rect.x + rect.width > left)).toBe(false);
    expect(rects.map((rect) => rect.width).reduce((sum, width) => sum + width)).toBe(
      384 - (right - left),
    );
  });

  it('ends a cut wash at its own end when the next cone stands farther along', () => {
    const { painter, rects } = recordingPainter();
    const wash = { from: 0, to: 120, top: 100, bottom: 104, alpha: 0.3, cut: true };

    drawWash(painter, { wash, color: 'dark', cones: [cone], cameraX: 0, lit: false });

    expect(rects).toEqual([expect.objectContaining({ x: 0, width: 120 })]);
  });

  it('grows a wash across its width, and brighter while the exit waits', () => {
    const { painter, rects } = recordingPainter();
    const wash = {
      from: 0,
      to: 64,
      top: 0,
      bottom: 10,
      alpha: 0,
      alphaTo: 0.12,
      litAlpha: 0.04,
      litAlphaTo: 0.2,
    };

    drawWash(painter, { wash, color: 'amber', cones: [], cameraX: 0, lit: false });
    drawWash(painter, { wash, color: 'amber', cones: [], cameraX: 0, lit: true });

    const [first, last] = [rects[0], rects[7]];
    expect(last.alpha).toBeGreaterThan(first.alpha);
    expect(rects[15].alpha).toBeGreaterThan(last.alpha);
  });
});

describe("a cave's shade", () => {
  it('darkens what is under it (multiply) and leaves the canvas drawing as before', () => {
    const { painter, rects } = recordingPainter();
    const wash = { from: 100, to: 200, top: 120, bottom: 184, alpha: 0.35, blend: 'multiply' };
    drawWash(painter, { wash, color: 'teal', cones: [], cameraX: 0, lit: false });

    expect(rects[0]).toMatchObject({ alpha: 0.35, blend: 'multiply' });
    expect(painter.context.globalCompositeOperation).toBe('source-over');
  });
});
