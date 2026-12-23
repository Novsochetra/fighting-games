import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { drawZoneScenes } from '../../../../src/render/scene/zone-scenes.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const mission = { length: 2000, zones: [{ left: 300, right: 1452, scene: 'field' }] };

function record(own) {
  const image = { width: 300, height: 216, recordingId: () => 'img(shafts)' };
  const layer = { name: 'shafts', parallax: 0.5, ready: true, image, ...own };
  const backdrop = {
    zoneScenes: { byName: { field: { layers: [layer], fronts: [] } }, halo: { ready: false } },
  };
  const { context, log } = createRecordingContext(null);
  const look = { game: { tickCount: 0 }, backdrop, cameraX: 400, mission };
  drawZoneScenes(createPainter(context), () => {}, look, 'back');

  return log;
}

describe('a layer of light among the painted ones', () => {
  it('is added to what lies behind it, thinned as it asks, and the next is laid as before', () => {
    const log = record({ blend: 'lighter', alpha: 0.4 });
    const drawn = log.findIndex((call) => call.startsWith('drawImage(img(shafts)'));

    expect(log.indexOf('globalAlpha=0.4')).toBeLessThan(drawn);
    expect(log.indexOf('globalCompositeOperation=lighter')).toBeLessThan(drawn);
    expect(log.lastIndexOf('globalCompositeOperation=source-over')).toBeGreaterThan(drawn);
    expect(log.lastIndexOf('globalAlpha=1')).toBeGreaterThan(drawn);
  });

  it('is laid as it is painted where it asks for nothing', () => {
    const log = record({});

    expect(log.some((call) => /^global(Alpha|Composite)/.test(call))).toBe(false);
  });
});
