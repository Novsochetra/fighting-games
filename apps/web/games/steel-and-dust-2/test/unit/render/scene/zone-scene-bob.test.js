import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { drawZoneScenes } from '../../../../src/render/scene/zone-scenes.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const mission = { length: 2000, zones: [{ left: 300, right: 1452, scene: 'market' }] };
const TOP = 100;

function rowsOver(ticks, own) {
  const image = { width: 300, height: 40, recordingId: () => 'img(raft)' };
  const layer = { name: 'raft', parallax: 1, offsetY: TOP, ready: true, image, ...own };
  const backdrop = {
    zoneScenes: { byName: { market: { layers: [layer], fronts: [] } }, halo: { ready: false } },
  };

  return Array.from({ length: ticks }, (_, tickCount) => {
    const { context, log } = createRecordingContext(null);
    const look = { game: { tickCount }, backdrop, cameraX: 400, mission };
    drawZoneScenes(createPainter(context), () => {}, look, 'back');
    const drawn = log.find((call) => call.startsWith('drawImage(img(raft)'));

    return Number(drawn.split(',')[2].replace(')', ''));
  });
}

describe('a raft among the painted layers', () => {
  it('lifts and sinks a pixel on the water', () => {
    expect(new Set(rowsOver(360, { bob: 0.7 }))).toEqual(new Set([TOP - 1, TOP, TOP + 1]));
  });

  it('keeps a time of its own beside another', () => {
    expect(rowsOver(360, { bob: 0.7, bobAt: 2.1 })).not.toEqual(rowsOver(360, { bob: 0.7 }));
  });

  it('lies still where it is not told to', () => {
    expect(new Set(rowsOver(360, {}))).toEqual(new Set([TOP]));
  });
});
