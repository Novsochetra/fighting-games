import { describe, expect, it } from 'vitest';
import { cloudFlashAt, drawCloudFlash } from '../../../../src/render/scene/ambient/cloud-flash.js';
import { createPainter } from '../../../../src/render/painter.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';
import { drawnPieces, fakeFx } from './fx-fakes.js';

const FLASH = { period: 360, x: 128, y: 0, width: 256, height: 100, alpha: 0.35, wash: 0.04 };
const colors = { strike: ['#fff', '#58f'] };

function flashStarts(ticks) {
  return Array.from({ length: ticks }, (_, tick) => tick).filter(
    (tick) => cloudFlashAt(FLASH, tick)?.age === 0,
  );
}

describe('sheet lightning in the storm cloud', () => {
  it('flickers on, off and on again, three to nine seconds apart', () => {
    const starts = flashStarts(360 * 20);
    const gaps = starts.slice(1).map((start, i) => start - starts[i]);
    const lit = Array.from({ length: 13 }, (_, age) => cloudFlashAt(FLASH, starts[0] + age).lit);

    expect(starts).toHaveLength(20);
    expect(Math.min(...gaps)).toBeGreaterThanOrEqual(180);
    expect(Math.max(...gaps)).toBeLessThanOrEqual(540);
    expect(lit.filter(Boolean)).toHaveLength(10);
  });

  it('strikes near once in so many flashes, on the tick the far one would come', () => {
    const near = { ...FLASH, every: 4 };
    const starts = flashStarts(360 * 16);
    const struck = starts.filter((tick) => cloudFlashAt(near, tick)?.age === 0);

    expect(struck).toEqual(starts.filter((_, i) => i % 4 === 0));
  });

  it('lights the cloud and, on its first tick only, washes the screen faintly', () => {
    const [start] = flashStarts(360);
    const logAt = (tick) => {
      const { context, log } = createRecordingContext(null);
      const sprites = fakeFx(['fx-cloud']);
      drawCloudFlash(createPainter(context), { effect: FLASH, tick, colors, sprites });

      return log;
    };

    expect(drawnPieces(logAt(start))).toEqual(['fx-cloud']);
    expect(logAt(start)).toContain('fillRect(0,0,384,216)');
    expect(logAt(start + 1)).not.toContain('fillRect(0,0,384,216)');
    expect(logAt(start + 7)).toEqual([]);
  });
});

describe('lightning far off behind the rain', () => {
  const soft = { ...FLASH, soft: true };

  it('comes at the moment a sharp one would, swells and dies away without a dark tick', () => {
    const [start] = flashStarts(360);
    const strengths = Array.from(
      { length: 40 },
      (_, age) => cloudFlashAt(soft, start + age)?.strength ?? 0,
    );
    const lit = strengths.filter((strength) => strength > 0);

    expect(strengths[0]).toBeGreaterThan(0);
    expect(Math.max(...strengths)).toBe(1);
    expect(lit).toEqual(strengths.slice(0, lit.length));
    expect(lit[lit.length - 1]).toBeLessThan(0.1);
  });

  it('may light a picture of its own', () => {
    const [start] = flashStarts(360);
    const { context, log } = createRecordingContext(null);
    const effect = { ...soft, sprite: 'cloud-lit' };
    const sprites = fakeFx(['cloud-lit']);
    drawCloudFlash(createPainter(context), { effect, tick: start + 2, colors, sprites });

    expect(drawnPieces(log)).toEqual(['cloud-lit']);
  });
});
