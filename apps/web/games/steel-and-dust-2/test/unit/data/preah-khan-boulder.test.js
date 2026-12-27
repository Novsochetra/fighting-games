import { describe, expect, it } from 'vitest';
import { FX_SPRITES } from '../../../src/data/fx-sprites.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const { frameWidth, frameHeight, frames } = FX_SPRITES.pkBoulder;
const picture = readPngAlpha(new URL('../../../assets/sprites/fx/pkBoulder.png', import.meta.url));
// lighter than any stone of the galleries' wall in the shade
const LIGHT = 165;
const lightOf = ([red, green, blue]) => red * 0.3 + green * 0.59 + blue * 0.11;

function lightShareOf(frame) {
  const spots = Array.from({ length: frameWidth * frameHeight }, (_, i) => [
    frame * frameWidth + (i % frameWidth),
    Math.floor(i / frameWidth),
  ]).filter(([x, y]) => picture.alpha(x, y) > 0);

  return spots.filter(([x, y]) => lightOf(picture.rgb(x, y)) > LIGHT).length / spots.length;
}

// Bug: in three of its turns it was as brown as the wall behind it, and the flying stone could hardly be seen coming.
describe("the Boulder Thrower's stone in the air", () => {
  it.each(Array.from({ length: frames }, (_, frame) => frame))(
    'shows a bright broken face in picture %i of its turn',
    (frame) => {
      expect(lightShareOf(frame)).toBeGreaterThan(1 / 7);
    },
  );
});
