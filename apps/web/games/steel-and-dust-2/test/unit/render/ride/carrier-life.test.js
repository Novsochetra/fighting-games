import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { drawCarrier } from '../../../../src/render/ride/carrier.js';
import {
  drawCarrierDust,
  drawSwayingRope,
  ropeLean,
} from '../../../../src/render/ride/carrier-life.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const COLORS = { dust: 'tan', rope: 'sienna', ropeEdge: 'black' };

// the rects laid, each with the colour it was laid in
function rectsOf(draw) {
  const { context, log } = createRecordingContext({ width: 384, height: 216 });
  draw(createPainter(context));
  let color = null;

  return log.flatMap((call) => {
    if (call.startsWith('fillStyle=')) {
      color = call.slice('fillStyle='.length);
    }

    const rect = call.match(/^fillRect\((-?\d+),(-?\d+),(\d+),(\d+)\)$/);

    return rect ? [{ color, x: +rect[1], y: +rect[2], width: +rect[3], height: +rect[4] }] : [];
  });
}

const under = { left: 100, width: 60, bottom: 150 };
const dustAt = (tick, gusting = false) =>
  rectsOf((painter) =>
    drawCarrierDust(painter, { carrier: { dust: true }, under, tick, gusting, colors: COLORS }),
  );

describe('dust off a carrier', () => {
  it('falls in specks from under its deck, a few more while the wind gusts', () => {
    const specks = dustAt(45);
    expect(specks.length).toBeGreaterThanOrEqual(4);
    for (const speck of specks) {
      expect(speck.y).toBeGreaterThanOrEqual(under.bottom);
      expect(speck.x).toBeGreaterThanOrEqual(under.left - 2);
      expect(speck.x).toBeLessThanOrEqual(under.left + under.width + 2);
    }

    expect(dustAt(45, true).length).toBeGreaterThan(specks.length);
  });

  it('is not shed by a carrier without it', () => {
    const rects = rectsOf((painter) =>
      drawCarrierDust(painter, { carrier: {}, under, tick: 45, gusting: true, colors: COLORS }),
    );
    expect(rects).toEqual([]);
  });
});

describe('a swaying rope', () => {
  it('leans out at its top while its foot stays on the carrier', () => {
    const rope = rectsOf((painter) =>
      drawSwayingRope(painter, { x: 50, top: 0, foot: 120, lean: 2, colors: COLORS }),
    ).filter((rect) => rect.color === 'sienna');
    expect(rope[0]).toMatchObject({ x: 52, y: 0 });
    expect(rope.at(-1).x).toBe(50);
    expect(rope.reduce((rows, rect) => rows + rect.height, 0)).toBe(120);
  });

  it('swings each rope out of phase with the next', () => {
    const carrier = { ropeSway: 2 };
    const leans = [0, 1].map((index) => ropeLean(carrier, { tick: 10, index }));

    expect(Math.abs(leans[0])).toBeLessThanOrEqual(2);
    expect(leans[0]).not.toBeCloseTo(leans[1]);
  });

  it('hangs straight down from a pulley in sight where its carrier says so (`ropeStills`)', () => {
    const picture = { ready: true, image: { width: 80, height: 60 } };
    const carrier = { picture, frames: [], top: 60, ropes: [40], ropeSway: 2 };
    const look = { tick: 15, skyY: 0, held: true };
    const spot = { x: 100, width: 80, floor: 150 };
    const columnsOf = (options) => {
      const rects = rectsOf((painter) =>
        drawCarrier(painter, { carrier: { ...carrier, ...options }, spot, look, colors: COLORS }),
      );

      return new Set(rects.filter(({ color }) => color === 'sienna').map(({ x }) => x));
    };

    expect(columnsOf({ ropeStills: true })).toEqual(new Set([140]));
    expect(columnsOf({}).size).toBeGreaterThan(1);
  });
});
