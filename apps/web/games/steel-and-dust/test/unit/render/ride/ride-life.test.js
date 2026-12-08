import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { drawRideLife } from '../../../../src/render/ride/ride-life.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const ride = {
  kind: 'fall',
  time: 30,
  brace: 20,
  length: 200,
  from: { floor: 120, screenX: 100, cameraX: 0 },
  to: { floor: 160, screenX: 100, cameraX: 0 },
  carrier: { x: 100, width: 64 },
};
const colors = { dust: '#cba', core: '#fff', glow: '#ffd', wash: '#345' };

function lightened(art) {
  const { context, log } = createRecordingContext(null);
  drawRideLife(createPainter(context), { scene: {}, ride, art, progress: 0.1, colors });

  return log.includes('globalCompositeOperation=lighter');
}

describe("the hole's daylight over a fall", () => {
  it('follows the fallers unless the ride art lights its own landing', () => {
    expect(lightened(null)).toBe(true);
    expect(lightened({ holeLight: false })).toBe(false);
  });
});
