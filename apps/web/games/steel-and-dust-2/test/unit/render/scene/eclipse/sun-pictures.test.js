import { describe, expect, it } from 'vitest';
import { flareOf } from '../../../../../src/render/scene/eclipse/draw-sun.js';
import { coronaPicture, warmCrown } from '../../../../../src/render/scene/eclipse/sun-pictures.js';
import { RecordingCanvas } from '../../../../support/recording-canvas.js';

const look = { radius: 13, colors: { corona: ['a', 'b', 'c', 'd'] } };

function eclipseOf() {
  const eclipse = { baked: new Map(), made: 0 };
  eclipse.createCanvas = (width, height) => {
    eclipse.made++;

    return new RecordingCanvas(width, height);
  };

  return eclipse;
}

describe("the crown's pictures", () => {
  it('are all made ahead, one at a time, so a stroke of light makes none of its own', () => {
    const eclipse = eclipseOf();
    warmCrown(eclipse, look);
    expect(eclipse.made).toBe(1);

    for (let i = 0; i < 40; i++) {
      warmCrown(eclipse, look);
    }

    const { made } = eclipse;
    for (let tick = 0; tick < 60; tick++) {
      const flare = flareOf({ tickCount: tick, stage: { sunFlareAt: 0 } });
      coronaPicture(eclipse, { ...look, frame: tick, flare });
    }

    expect(eclipse.made).toBe(made);
  });
});
