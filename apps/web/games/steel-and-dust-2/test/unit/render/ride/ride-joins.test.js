import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { drawJoins } from '../../../../src/render/ride/ride-joins.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const kit = (id) => ({ width: 128, height: 128, recordingId: () => id });
const ride = { kind: 'fall', from: { screenX: 100 }, carrier: { width: 80 } };
const upper = { kit: kit('upper'), cameraX: 0, offsetY: -120 };
const lower = { kit: kit('lower'), cameraX: 0, offsetY: 120 };

function kitsDrawn(seams, zones = { lower, upper }) {
  const { context, log } = createRecordingContext(null);
  const art = { shaft: { seams } };
  const scene = { theme: 'samborPreiKuk', game: { terrain: {} } };

  drawJoins(createPainter(context), { scene, ride, ...zones, art });

  return new Set(
    log.filter((call) => call.startsWith('drawImage(')).map((call) => call.split(',')[0]),
  );
}

describe('where a ride meets the zones it leaves and reaches', () => {
  it("lays courses under the zone above and over the zone below, as every road's shafts do", () => {
    expect(kitsDrawn(true)).toEqual(new Set(['drawImage(upper', 'drawImage(lower']));
  });

  it('lays none over a zone below that opens on the sky (`under`), only under the zone above', () => {
    expect(kitsDrawn('under')).toEqual(new Set(['drawImage(upper']));
  });

  it("lays a zone's own block tile past it, not its kit's cells, where it has one", () => {
    const wall = { block: kit('block'), cap: null, shading: {} };
    const zones = { lower: { ...lower, wall }, upper: { ...upper, wall } };

    expect(kitsDrawn(true, zones)).toEqual(new Set(['drawImage(block']));
  });

  it('lays no courses at all for a shaft that asks for none', () => {
    expect(kitsDrawn(false)).toEqual(new Set());
  });
});
