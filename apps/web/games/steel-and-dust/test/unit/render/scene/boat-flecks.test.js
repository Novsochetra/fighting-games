import { describe, expect, it } from 'vitest';
import { FX_COLORS } from '../../../../src/art/fx-colors.js';
import { drawFounderFoam, flecksOf } from '../../../../src/render/scene/boat-flecks.js';
import { boundsOf, drawnRects, recordingPainter } from '../fx/fx-recorder.js';

const boat = { kind: 'pdPunt', side: -1, berth: 0 };
const hull = { place: { x: 100, turned: false }, width: 120, waterline: 190 };
const flecks = (changes = {}, tick = 0) => flecksOf({ boat, ...hull, tick, ...changes });

describe("the foam along a raiders' hull on silt", () => {
  it('is a few uneven flecks within the hull, the longest at the bow', () => {
    const found = flecks();
    const widths = found.map(({ width }) => width);

    expect(found.length).toBeGreaterThanOrEqual(3);
    expect(new Set(widths).size).toBeGreaterThan(1);
    expect(widths[0]).toBe(Math.max(...widths));
    expect(Math.min(...found.map(({ x }) => x))).toBeGreaterThanOrEqual(100);
    expect(Math.max(...found.map(({ x, width }) => x + width))).toBeLessThanOrEqual(220);
  });

  it('has its bow where the boat has hers', () => {
    const [toTheRight] = flecks();
    const [turned] = flecks({ place: { x: 100, turned: true } });

    expect(toTheRight.x).toBeGreaterThan(160);
    expect(turned.x).toBeLessThan(160);
  });

  it('differs from boat to boat and from beat to beat', () => {
    const ofBoat = (changes) => JSON.stringify(flecks({ boat: { ...boat, ...changes } }));

    expect(ofBoat({ berth: 1 })).not.toBe(ofBoat({}));
    expect(ofBoat({ side: 1 })).not.toBe(ofBoat({}));
    expect(flecks({}, 8)).not.toEqual(flecks({}, 0));
  });
});

describe('the foam over a hull that founders on silt', () => {
  function foamAt(tick) {
    const { painter, context, log } = recordingPainter();
    drawFounderFoam(painter, { ...hull, tick, foam: FX_COLORS.siltFoam });

    return { rects: drawnRects(log), alphaLeft: context.globalAlpha };
  }

  it('is level strokes past both her ends, at her waterline', () => {
    const { rects } = foamAt(0);
    const { left, right, top, bottom } = boundsOf(rects);

    expect(left).toBeLessThan(100);
    expect(right).toBeGreaterThan(220);
    expect(rects.every(({ height }) => height === 1)).toBe(true);
    expect(new Set(rects.map(({ width }) => width)).size).toBeGreaterThan(3);
    expect(top).toBeGreaterThan(190 - 6);
    expect(bottom).toBeLessThanOrEqual(190 + 2);
  });

  it('opens and closes over her, and leaves what is drawn next at full strength', () => {
    const strokesAt = (tick) => foamAt(tick).rects.filter(({ width }) => width > 1);

    expect(strokesAt(14)).not.toEqual(strokesAt(0));
    expect(foamAt(14).alphaLeft).toBe(1);
  });
});
