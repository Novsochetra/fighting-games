import { describe, expect, it } from 'vitest';
import { FX_COLORS } from '../../../../src/art/fx-colors.js';
import { drawSinkFoam } from '../../../../src/render/scene/boat-water.js';
import { boundsOf, drawnRects, recordingPainter } from '../fx/fx-recorder.js';

const HULL = { place: { x: 100 }, width: 120, foam: FX_COLORS.foam, waterline: 190 };

function foamAt(tick) {
  const { painter, context, log } = recordingPainter();
  drawSinkFoam(painter, { ...HULL, tick });

  return { rects: drawnRects(log), alphaLeft: context.globalAlpha };
}

describe('the foam over a hull going down', () => {
  it('is a broken ring past both her ends, at her waterline', () => {
    const { rects } = foamAt(0);
    const { left, right, top, bottom } = boundsOf(rects);

    expect(left).toBeLessThan(100);
    expect(right).toBeGreaterThan(220);
    expect(new Set(rects.map(({ x }) => x)).size).toBeLessThan(right - left);
    expect(top).toBeGreaterThan(190 - 6);
    expect(bottom).toBeLessThanOrEqual(191);
  });

  it('churns from tick to tick, and leaves what is drawn next at full strength', () => {
    const ringAt = (tick) => foamAt(tick).rects.filter(({ y }) => y === HULL.waterline);

    expect(ringAt(3)).not.toEqual(ringAt(0));
    expect(foamAt(3).alphaLeft).toBe(1);
  });
});
