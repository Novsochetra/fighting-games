import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { drawFighterLight } from '../../../../src/render/scene/fighter-light.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const halo = { ready: true, image: { width: 40, height: 42, recordingId: () => 'img(halo)' } };
const fighters = [
  { x: 100, y: 184 },
  { x: 900, y: 184 },
  { x: 150, y: 184, removed: true },
];

function record(backdrop) {
  const { context, log } = createRecordingContext(null);
  drawFighterLight(createPainter(context), { game: { fighters }, backdrop, cameraX: 0 });

  return log;
}

describe('the glow behind the fighters on a night road', () => {
  it('lights every fighter on the screen, added onto the scene', () => {
    const log = record({ fighterLight: true, zoneScenes: { halo } });

    expect(log).toContain('globalCompositeOperation=lighter');
    expect(log.filter((call) => call.startsWith('drawImage(img(halo)'))).toHaveLength(1);
  });

  it('draws nothing on a road that has none', () => {
    expect(record({ zoneScenes: { halo } })).toEqual([]);
    expect(record(undefined)).toEqual([]);
  });
});
