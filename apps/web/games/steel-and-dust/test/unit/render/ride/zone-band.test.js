import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { drawArrivingFronts, drawBandFronts } from '../../../../src/render/ride/zone-band.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const image = (name) => ({ width: 400, height: 40, recordingId: () => `img(${name})` });
const front = (name, parallax) => ({
  name,
  parallax,
  offsetY: 176,
  ready: true,
  image: image(name),
});
const zoneScenes = {
  byName: { terrace: { layers: [], fronts: [front('grass', 1.3), front('crane', 1)] } },
};
const mission = { length: 3000, zones: [{ left: 0, right: 1152, scene: 'terrace' }] };
const zoom = { time: 0, duration: 1, amount: 0, x: 0, y: 0 };
const camera = { shakeTime: 0, kickX: 0, kickY: 0, zoom };
const scene = { game: { tickCount: 0, camera }, backdrop: { zoneScenes }, mission };

function drawn(draw) {
  const { context, log } = createRecordingContext(null);
  draw(createPainter(context));

  return log;
}

// the rows the screen is shifted down by before each front is laid
function frontRows(log) {
  let row = null;
  const rows = {};
  for (const entry of log) {
    if (entry.startsWith('setTransform(')) {
      row = Number(entry.slice(13, -1).split(',')[5]) / 2;
    } else if (entry.startsWith('drawImage(img(')) {
      rows[entry.slice('drawImage(img('.length, entry.indexOf(')'))] = row;
    }
  }

  return rows;
}

describe("the zone left's fronts on a ride", () => {
  it('sink with its band, every one of them', () => {
    const log = drawn((painter) => drawBandFronts(painter, { scene, cameraX: 0, offsetY: 40 }));

    expect(frontRows(log)).toEqual({ grass: 40, crane: 40 });
  });

  it('are not drawn once the band is two screens away', () => {
    const log = drawn((painter) => drawBandFronts(painter, { scene, cameraX: 0, offsetY: 432 }));

    expect(log.some((entry) => entry.startsWith('drawImage('))).toBe(false);
  });
});

describe("the zone ahead's near fronts at the end of a ride", () => {
  const arriving = (time) =>
    drawn((painter) =>
      drawArrivingFronts(painter, {
        scene,
        ride: { time, length: 420 },
        zone: { cameraX: 0, offsetY: -2 },
      }),
    );

  it("are not drawn before the ride's last 30 ticks", () => {
    expect(arriving(380).some((entry) => entry.startsWith('drawImage('))).toBe(false);
  });

  it('rise from under the screen into place, the nearest only', () => {
    expect(frontRows(arriving(390))).toEqual({ grass: -2 + 48 });
    expect(frontRows(arriving(405))).toEqual({ grass: -2 + 24 });
    expect(frontRows(arriving(420))).toEqual({ grass: -2 });
  });
});
