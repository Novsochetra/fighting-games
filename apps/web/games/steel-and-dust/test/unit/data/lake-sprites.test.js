import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const GAME_ROOT = join(import.meta.dirname, '../../..');
const art = (name) => readPngAlpha(join(GAME_ROOT, 'assets/sprites/lake', LAKE_SPRITES[name].file));

describe('the lake sprites', () => {
  it('are each a row of whole frames', () => {
    for (const [name, sprite] of Object.entries(LAKE_SPRITES)) {
      const image = art(name);

      expect(image.width, name).toBe(sprite.frameWidth * (sprite.frames ?? 1));
      expect(image.height, name).toBe(sprite.frameHeight);
    }
  });

  it('keep their anchors inside their frames', () => {
    for (const [name, sprite] of Object.entries(LAKE_SPRITES)) {
      expect(sprite.anchorX, name).toBeLessThan(sprite.frameWidth);
      expect(sprite.anchorY, name).toBeLessThan(sprite.frameHeight);
    }
  });
});
