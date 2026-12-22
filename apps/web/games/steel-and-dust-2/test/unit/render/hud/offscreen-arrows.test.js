import { describe, expect, it } from 'vitest';
import { drawOffscreenArrows } from '../../../../src/render/hud/alerts.js';
import { drawnRects, recordingPainter } from '../fx/fx-recorder.js';

function arrowsFor(fields) {
  const { painter, log } = recordingPainter();
  const raider = { side: 'enemy', state: 'walk', x: 900, y: 184, scale: 1, def: {}, ...fields };
  drawOffscreenArrows(painter, {
    mode: 'play',
    tickCount: 8,
    camera: { x: 0 },
    fighters: [raider],
  });

  return drawnRects(log);
}

describe("the arrows at the screen's edge", () => {
  it('point to a raider on his way in, not to one who waits at his post', () => {
    expect(arrowsFor({}).length).toBeGreaterThan(0);
    expect(arrowsFor({ posted: { zone: 1, wave: 0 } })).toEqual([]);
  });
});
