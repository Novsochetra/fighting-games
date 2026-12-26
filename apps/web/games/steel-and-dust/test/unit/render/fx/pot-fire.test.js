import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../../src/config.js';
import { FX_SCALE, FX_SPRITES } from '../../../../src/data/fx-sprites.js';
import { loadFxSheets } from '../../../../src/render/fx/fx-sheets.js';
import { drawProjectiles } from '../../../../src/render/fx/hazards.js';
import { SHOT_RULES } from '../../../../src/sim/hazards/shot-rules.js';
import { FakeImage } from '../../../support/fake-image.js';
import { RecordingCanvas } from '../../../support/recording-canvas.js';
import { drawnRects, recordingPainter } from './fx-recorder.js';

const SHEETS = loadFxSheets({
  createImage: () => new FakeImage(),
  createCanvas: () => new RecordingCanvas(),
  baseUrl: '',
});
const LAST_TICK = SHOT_RULES.fire.range - 1;
const FIRE = { kind: 'fire', x: 200, y: GROUND_Y, direction: 1 };

function framesOf(log) {
  return log
    .filter((entry) => entry.startsWith('drawImage('))
    .map((entry) => entry.slice('drawImage('.length, -1).split(','))
    .map(([image, sx]) => ({ image, frame: Number(sx) / FX_SPRITES.blaze.frameWidth }));
}

function drawnAt(time) {
  const { painter, log } = recordingPainter();
  drawProjectiles(painter, [{ ...FIRE, time }], SHEETS);

  const alpha = log.find((entry) => entry.startsWith('globalAlpha='));

  return {
    images: framesOf(log),
    rects: drawnRects(log),
    alpha: Number(alpha?.slice('globalAlpha='.length)),
  };
}

const frameAt = (time) => drawnAt(time).images[0].frame;

describe('the fire a broken fire pot leaves on the road', () => {
  it('is the painted flame on every tick it burns, with no bars drawn in code', () => {
    for (let time = 0; time <= LAST_TICK; time++) {
      const { images, rects } = drawnAt(time);

      expect(images).toHaveLength(1);
      expect(images[0].image).toContain('blaze.png');
      expect(rects).toHaveLength(0);
    }
  });

  it('catches, flickers through its flames and dies down before it is gone', () => {
    const burning = new Set([20, 25, 30, 35].map(frameAt));

    expect(frameAt(0)).toBe(0);
    expect(burning).toEqual(new Set([1, 2, 3, 4]));
    expect(frameAt(LAST_TICK)).toBe(FX_SPRITES.blaze.frames - 1);
  });

  it('burns at full strength, then fades out by the tick it is taken off the road', () => {
    expect(drawnAt(60).alpha).toBe(1);
    expect(drawnAt(LAST_TICK).alpha).toBeGreaterThan(0);
    expect(drawnAt(LAST_TICK).alpha).toBeLessThan(0.1);
  });

  it('is as wide as what it burns', () => {
    const { width } = SHOT_RULES.fire.area(FIRE);
    const drawn = FX_SPRITES.blaze.frameWidth * FX_SCALE;

    expect(drawn).toBeGreaterThanOrEqual(width);
    expect(drawn).toBeLessThan(width * 1.4);
  });
});
