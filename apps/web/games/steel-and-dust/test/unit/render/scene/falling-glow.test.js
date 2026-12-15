import { describe, expect, it } from 'vitest';
import { drawBurningWarning, drawFallingGlow } from '../../../../src/render/scene/falling-glow.js';

function recordingContext() {
  const calls = [];
  const context = {
    globalCompositeOperation: 'source-over',
    save: () => calls.push(['save']),
    restore: () => calls.push(['restore']),
    drawImage: (image, x, y) => calls.push(['draw', context.globalCompositeOperation, x, y]),
  };

  return { context, calls };
}

const HALO = { ready: true, image: { width: 64, height: 64 } };
const falling = { x: 200, y: 120, state: 'falling' };

describe("a falling block's glow", () => {
  it('lights the air round a burning block as it falls, added over the scene', () => {
    const { context, calls } = recordingContext();

    drawFallingGlow(context, { block: falling, fx: { halo: HALO }, name: 'halo', height: 16 });

    expect(calls).toEqual([['save'], ['draw', 'lighter', 168, 80], ['restore']]);
  });

  it('draws nothing for a road that names no glow, nor before the block lets go', () => {
    const { context, calls } = recordingContext();

    drawFallingGlow(context, { block: falling, fx: { halo: HALO }, name: undefined, height: 16 });
    drawFallingGlow(context, {
      block: { ...falling, state: 'warning' },
      fx: { halo: HALO },
      name: 'halo',
      height: 16,
    });

    expect(calls).toEqual([]);
  });
});

describe("a burning block's warning", () => {
  const POOL = { ready: true, image: { width: 88, height: 14 } };
  const warning = { x: 200, floor: 184, ceiling: -48, state: 'warning' };
  const look = { tick: 12, colors: { ring: 'ring', core: 'core' } };

  function drawnWarning(block, name) {
    const { context, calls } = recordingContext();
    const rects = [];
    const painter = {
      context,
      alpha: () => painter,
      use: () => painter,
      rect: (...args) => rects.push(args) && painter,
    };

    drawBurningWarning(painter, { block, fx: { pool: POOL }, name, progress: 0.5, look });

    return { calls, rects };
  }

  it("lays its fire's light on the floor under it and drops embers onto it", () => {
    const { calls, rects } = drawnWarning(warning, 'pool');

    expect(calls).toEqual([['save'], ['draw', 'lighter', 156, 174], ['restore']]);
    expect(rects.length).toBeGreaterThan(0);
    rects.forEach(([, y]) => {
      expect(y).toBeGreaterThanOrEqual(0);
      expect(y).toBeLessThan(warning.floor);
    });
  });

  it('shows nothing on a road that names no warning, nor once the block lets go', () => {
    expect(drawnWarning(warning, undefined)).toEqual({ calls: [], rects: [] });
    expect(drawnWarning({ ...warning, state: 'falling' }, 'pool')).toEqual({
      calls: [],
      rects: [],
    });
  });
});
