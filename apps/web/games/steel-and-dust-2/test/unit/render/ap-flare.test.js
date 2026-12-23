import { describe, expect, it } from 'vitest';
import { AP_COLORS } from '../../../src/art/ap-colors.js';
import { AP_GROUND_MARKS, AP_HAZARD_DRAWERS } from '../../../src/render/fx/ap-hazards.js';
import { createPainter } from '../../../src/render/painter.js';
import { createRecordingContext } from '../../support/recording-canvas.js';

const FLARE = { x: 200, y: 184, time: 1 };
const HALF_HER_FACE = 11;

function barsOf(draw) {
  const { context, log } = createRecordingContext(null);
  draw(createPainter(context), FLARE, null, {});
  let alpha = 1;
  const bars = [];
  for (const line of log) {
    alpha = Number(line.match(/^globalAlpha=(.*)/)?.[1] ?? alpha);
    const [x, , width] =
      line
        .match(/^fillRect\((.*)\)/)?.[1]
        .split(',')
        .map(Number) ?? [];
    if (width) {
      bars.push({ from: x - FLARE.x, to: x + width - FLARE.x, alpha });
    }
  }

  return { bars, log };
}

describe('her light as it flares up', () => {
  it('goes up before her in a few faint rays, none of them over her face', () => {
    const { bars } = barsOf(AP_HAZARD_DRAWERS.apFlare);

    expect(bars.length).toBeGreaterThan(2);
    for (const { from, to, alpha } of bars) {
      expect(from >= HALF_HER_FACE || to <= -HALF_HER_FACE).toBe(true);
      expect(alpha).toBeLessThanOrEqual(0.3);
    }
  });

  it('stands whole behind her', () => {
    const { bars, log } = barsOf(AP_GROUND_MARKS.apFlare);

    expect(bars.some(({ from, to }) => from < HALF_HER_FACE && to > -HALF_HER_FACE)).toBe(true);
    expect(log).toContain(`fillStyle=${AP_COLORS.pale}`);
  });
});
