import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { drawZoneLights } from '../../../../src/render/lights/zone-lights.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const pool = { ready: true, image: { width: 52, height: 12, recordingId: () => 'pool' } };
const zone = {
  lights: [
    { kind: 'wash', color: 'amber', from: 400, to: 440, top: 150, bottom: 184, alpha: 0.2 },
    { kind: 'glow', piece: 'pool-amber', x: 436, y: 182 },
  ],
};

function drawn(cameraX) {
  const { context, log } = createRecordingContext(null);
  const game = { stage: { zoneIndex: 0, exit: null }, tickCount: 0 };
  const mission = { theme: 'taProhm', zones: [zone] };
  drawZoneLights(createPainter(context), {
    game,
    mission,
    cameraX,
    pieces: { 'pool-amber': pool },
  });

  return log;
}

describe("a lamp's glow among a zone's lights", () => {
  it('lies over the washes, centred on its spot', () => {
    const log = drawn(300);
    const glow = log.indexOf('drawImage(pool,410,176)');

    expect(glow).toBeGreaterThan(-1);
    expect(log.slice(0, glow).some((call) => call.startsWith('fillRect('))).toBe(true);
  });

  it('is not drawn out of view', () => {
    expect(drawn(2000)).not.toContain('drawImage(pool,410,176)');
  });
});
