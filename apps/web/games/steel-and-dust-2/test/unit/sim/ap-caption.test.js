import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { HUD_BOTTOM } from '../../../src/render/hud/top-bar.js';
import { textWidth } from '../../../src/render/text/draw-text.js';
import { captionAt } from '../../../src/sim/bosses/ap-caption.js';

const camera = { x: 1000 };
const NAME = 'False Lights';
const HALF = textWidth(NAME, 1) / 2;
// a caption rises this much before it stands
const RISES = 14 * 0.8;

describe('the name of her great move', () => {
  it('stands over her crown while there is room for it', () => {
    expect(captionAt(camera, { x: 1190, y: 130 }, NAME)).toEqual({ x: 1190, y: 94 });
  });

  // called out from high up it stood behind the hearts
  it('stays clear of the hearts, the coins and the sides wherever she is', () => {
    for (let x = 0; x <= VIEW_WIDTH; x += 16) {
      for (let y = 40; y <= 150; y += 10) {
        const at = captionAt(camera, { x: camera.x + x, y }, NAME);
        expect(at.y - RISES).toBeGreaterThanOrEqual(HUD_BOTTOM + 8);
        expect(at.x - HALF - camera.x).toBeGreaterThanOrEqual(8);
        expect(at.x + HALF - camera.x).toBeLessThanOrEqual(VIEW_WIDTH - 8);
      }
    }
  });

  it('is beside her head, toward the middle of the picture, when her crown is too high for it', () => {
    const left = captionAt(camera, { x: 1060, y: 90 }, NAME);
    const right = captionAt(camera, { x: 1320, y: 90 }, NAME);
    expect(left.x - HALF).toBeGreaterThan(1060 + 24);
    expect(right.x + HALF).toBeLessThan(1320 - 24);
  });
});
