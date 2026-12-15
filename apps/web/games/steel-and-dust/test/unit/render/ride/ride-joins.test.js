import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { drawJoins } from '../../../../src/render/ride/ride-joins.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const kit = (id) => ({ width: 128, height: 128, recordingId: () => id });
const ride = { kind: 'fall', from: { screenX: 100 }, carrier: { width: 80 } };
const upper = { kit: kit('upper'), cameraX: 0, offsetY: -120 };
const lower = { kit: kit('lower'), cameraX: 0, offsetY: 120 };

function kitsDrawn(seams) {
  const { context, log } = createRecordingContext(null);
  const art = { shaft: { seams } };

  drawJoins(createPainter(context), { scene: { theme: 'banteaySrei' }, ride, lower, upper, art });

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

  it('lays no courses at all for a shaft that asks for none', () => {
    expect(kitsDrawn(false)).toEqual(new Set());
  });
});
