import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { drawZoneLights } from '../../../../src/render/lights/zone-lights.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const pictureOf = (name) => ({
  ready: true,
  image: { width: 52, height: 12, recordingId: () => name },
});
const pool = pictureOf('pool');
const zone = {
  lights: [
    { kind: 'wash', color: 'amber', from: 400, to: 440, top: 150, bottom: 184, alpha: 0.2 },
    { kind: 'glow', piece: 'pool-amber', x: 436, y: 182 },
  ],
};

const lapping = { ...pool, frames: ['low', 'high'].map(pictureOf), period: 30 };

function drawn(cameraX, lit = zone, { piece = pool, tickCount = 0 } = {}) {
  const { context, log } = createRecordingContext(null);
  const game = { stage: { zoneIndex: 0, exit: null }, tickCount };
  const mission = { theme: 'taProhm', zones: [lit] };
  drawZoneLights(createPainter(context), {
    game,
    mission,
    cameraX,
    pieces: { 'pool-amber': piece },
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

  it('plays its frames in turn, if its picture has any', () => {
    const shownAt = (tickCount) =>
      drawn(300, zone, { piece: lapping, tickCount })
        .filter((call) => call.startsWith('drawImage('))
        .map((call) => call.match(/\((\w+)/)[1]);

    expect(shownAt(0)).toHaveLength(1);
    expect(new Set([shownAt(0), shownAt(30)].flat())).toEqual(new Set(['low', 'high']));
    expect(shownAt(60)).toEqual(shownAt(0));
  });

  it('comes and goes with what throws it, by the camera in its zone', () => {
    const sun = { kind: 'glow', piece: 'pool-amber', x: 436, y: 182, seen: [100, 140, 180, 220] };
    const sunlit = { left: 200, lights: [sun] };
    const lying = 'drawImage(pool,410,176)';
    const lies = (cameraX) => drawn(cameraX, sunlit).includes(lying);
    const strengthAt = (cameraX) => {
      const log = drawn(cameraX, sunlit);

      return log.slice(0, log.indexOf(lying)).findLast((call) => call.startsWith('globalAlpha'));
    };

    expect([290, 320, 360, 400, 430].map(lies)).toEqual([false, true, true, true, false]);
    expect(strengthAt(320)).toMatch(/0\.\d+$/);
    expect(strengthAt(360)).toBeUndefined();
  });

  it('is not drawn out of view', () => {
    expect(drawn(2000)).not.toContain('drawImage(pool,410,176)');
  });
});
