import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { airDuring, drawRideAir } from '../../../../src/render/ride/ride-air.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const rain = { kind: 'rain', plane: 'front', count: 10, speed: 3, length: 6, drift: 0 };

function rectsDrawn(art) {
  const { context, log } = createRecordingContext(null);
  const scene = { theme: 'tonleSap', backdrop: {}, game: { tickCount: 40 } };
  drawRideAir(createPainter(context), { scene, art });

  return log.filter((call) => call.startsWith('fillRect(')).length;
}

describe("a ride's own air", () => {
  it('falls over the ride when its art gives it, and not otherwise', () => {
    expect(rectsDrawn({ ambient: [rain] })).toBeGreaterThan(0);
    expect(rectsDrawn({})).toBe(0);
  });
});

describe('an effect of the ride air with `during`', () => {
  it('plays only over its shares of the ride', () => {
    const late = { ...rain, during: [0.5, 1] };

    expect(airDuring([rain, late], 0.2)).toEqual([rain]);
    expect(airDuring([rain, late], 0.7)).toEqual([rain, late]);
  });
});
