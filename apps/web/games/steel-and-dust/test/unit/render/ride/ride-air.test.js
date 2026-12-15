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

describe('ride air laid on a shaft picture (`layer`)', () => {
  const glow = (layerName) => ({
    kind: 'lightSprites',
    plane: 'front',
    ...(layerName && { layer: layerName }),
    lights: [{ name: 'ring', x: 50, y: 20, alpha: 1, flicker: 0 }],
  });
  const ring = { ready: true, image: { width: 10, height: 10, recordingId: () => 'ring' } };
  const grotto = {
    name: 'grotto',
    from: 100,
    picture: { ready: true, image: { width: 384, height: 300 } },
  };

  function rowsDrawnAt(effect, scroll) {
    const { context, log } = createRecordingContext(null);
    const scene = {
      theme: 'tonleSap',
      backdrop: { zoneScenes: { fx: { ring } } },
      game: { tickCount: 0 },
    };
    const art = { ambient: [effect], shaft: { layers: [grotto] } };
    const layout = { scroll, direction: -1 };

    drawRideAir(createPainter(context), { scene, art, layout });

    return log.filter((call) => call.startsWith('setTransform(')).map((call) => call.split(',')[5]);
  }

  it('scrolls with that picture', () => {
    expect(rowsDrawnAt(glow('grotto'), 300)).toEqual([`${(216 - 300 + 100) * 2})`]);
    expect(rowsDrawnAt(glow('grotto'), 400)).toEqual([`${(216 - 400 + 100) * 2})`]);
  });

  it('stays still on the screen without one', () => {
    expect(rowsDrawnAt(glow(null), 300)).toEqual([]);
  });
});
