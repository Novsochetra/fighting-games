import { describe, expect, it, vi } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import {
  clipAboveLine,
  drawArrivingSky,
  footLine,
  kitLine,
} from '../../../../src/render/ride/arrival-kit.js';
import { VIEW_HEIGHT } from '../../../../src/config.js';
import { drawOpenSky } from '../../../../src/render/ride/open-sky.js';
import { TILE } from '../../../../src/render/tiles/tile-cells.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

// the open sky draws the zones' own skies, which these tests leave out
vi.mock('../../../../src/render/ride/open-sky.js', () => ({ drawOpenSky: vi.fn() }));

const ride = { to: { cameraX: 0, floor: 168 }, carrier: { x: 16, width: 32 } };
const art = { openAir: true, kitCourses: 2 };
// one span of open air by the carrier, where its shaft stays, and one away from it
const terrain = {
  water: [
    { from: 0, to: 64 },
    { from: 160, to: 224 },
  ],
};
const scene = { game: { terrain } };
const layoutAt = (offsetY) => ({ direction: 1, scroll: offsetY + 400, travel: 400 });

function drawSky(layout) {
  const { context, log } = createRecordingContext(null);
  drawOpenSky.mockClear();

  drawArrivingSky(createPainter(context), { view: {}, scene, ride, art, progress: 0.9, layout });

  return log;
}

describe("a ride's kit line", () => {
  it('is not there unless the ride carries its painted shaft up to the zone (`kitCourses`)', () => {
    expect(kitLine({ ride, art: {}, offsetY: -40 })).toBeNull();
    expect(kitLine({ ride, art: null, offsetY: -40 })).toBeNull();
  });

  it("lies that many courses under the arriving zone's walk line", () => {
    expect(kitLine({ ride, art, offsetY: -40 })).toBe(-40 + 168 + 2 * TILE);
  });

  it('clips nothing when there is no line', () => {
    const { context, log } = createRecordingContext(null);

    clipAboveLine(context, null);

    expect(log).toEqual([]);
  });
});

describe('the foot of the zone a ride leaves', () => {
  it("is not cut unless the ride asks, and then at the zone's own screen's foot", () => {
    expect(footLine({ art: {}, offsetY: 30 })).toBeNull();
    expect(footLine({ art: null, offsetY: 30 })).toBeNull();
    expect(footLine({ art: { cutsFoot: true }, offsetY: 30 })).toBe(30 + VIEW_HEIGHT);
  });
});

describe("the open sky over the arriving zone's open air", () => {
  it('shows only in the open columns away from the carrier, down to the kit line', () => {
    const log = drawSky(layoutAt(-16));

    const line = -16 + 168 + 2 * TILE;
    const columns = log.filter((entry) => entry.startsWith('rect('));
    expect(columns).toEqual([160, 176, 192, 208].map((x) => `rect(${x},0,${TILE},${line})`));
    expect(log).toContain('clip()');
    expect(drawOpenSky).toHaveBeenCalledTimes(1);
  });

  it("is not drawn while the kit line is at the screen's top or above it", () => {
    const log = drawSky(layoutAt(-200));

    expect(log).toEqual([]);
    expect(drawOpenSky).not.toHaveBeenCalled();
  });
});
