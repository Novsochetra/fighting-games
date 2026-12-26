import { describe, expect, it } from 'vitest';
import { FX_SCALE, FX_SPRITES } from '../../../../src/data/fx-sprites.js';
import { drawProjectiles } from '../../../../src/render/fx/hazards.js';
import { createTintCache } from '../../../../src/render/fighters/tint.js';
import { SHOT_RULES } from '../../../../src/sim/hazards/shot-rules.js';
import { drawnRects, recordingPainter } from './fx-recorder.js';

const sheets = {
  images: { blaze: { recordingId: () => 'blaze' } },
  ready: { blaze: true },
  tints: createTintCache(() => null),
};

function framesOf(log) {
  return log
    .filter((entry) => entry.startsWith('drawImage('))
    .map((entry) => entry.slice('drawImage('.length, -1).split(','))
    .map(([image, sx]) => ({ image, frame: Number(sx) / FX_SPRITES.blaze.frameWidth }));
}

function drawnAt(time) {
  const { painter, log } = recordingPainter();
  drawProjectiles(painter, [{ kind: 'fire', x: 200, y: 184, time, direction: 1 }], sheets, {});

  return { frames: framesOf(log), rects: drawnRects(log) };
}

describe('the fire a broken fire pot leaves on the road', () => {
  it('is the painted fire, with no bars drawn in code', () => {
    const { frames, rects } = drawnAt(40);

    expect(frames).toHaveLength(1);
    expect(frames[0].image).toBe('blaze');
    expect(rects).toHaveLength(0);
  });

  it('catches, flickers through its flames and dies down before it is gone', () => {
    const { range } = SHOT_RULES.fire;
    const burning = new Set([20, 25, 30, 35].map((time) => drawnAt(time).frames[0].frame));

    expect(drawnAt(0).frames[0].frame).toBe(0);
    expect(burning.size).toBe(4);
    expect(drawnAt(range - 1).frames[0].frame).toBe(FX_SPRITES.blaze.frames - 1);
  });

  it('is as wide as what it burns', () => {
    const { width } = SHOT_RULES.fire.area({ x: 200, y: 184 });
    const drawn = FX_SPRITES.blaze.frameWidth * FX_SCALE;

    expect(drawn).toBeGreaterThanOrEqual(width);
    expect(drawn).toBeLessThan(width * 1.4);
  });
});
