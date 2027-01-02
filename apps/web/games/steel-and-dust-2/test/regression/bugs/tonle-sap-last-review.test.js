import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const GAME = join(import.meta.dirname, '../../..');
const art = (...path) => readPngAlpha(join(GAME, 'assets', ...path));
const lakeSprite = (name) => art('sprites/lake', LAKE_SPRITES[name].file);

function paintedIn(image, [left, top, right, bottom], keep = () => true) {
  const spots = [];
  for (let x = left; x < right; x++) {
    for (let y = top; y < bottom; y++) {
      if (image.alpha(x, y) > 0 && keep(image.rgb(x, y))) {
        spots.push([x, y]);
      }
    }
  }

  return spots;
}

const isScarf = ([red, green, blue]) => red > 150 && green < 80 && blue < 80;
const span = (values) => Math.max(...values) - Math.min(...values);
const middle = (values) => values.reduce((sum, value) => sum + value, 0) / values.length;

describe('the Tonle Sap, as the last Fable review found it', () => {
  it('keeps the gyrocopter where it flies when the first blow scorches it', () => {
    const pilot = (name) => {
      const { frameWidth, frameHeight, anchorX } = LAKE_SPRITES[name];
      const scarf = paintedIn(lakeSprite(name), [0, 0, frameWidth, frameHeight], isScarf);

      return middle(scarf.map(([x]) => x)) - anchorX;
    };

    expect(Math.abs(pilot('gyroHit') - pilot('gyro'))).toBeLessThanOrEqual(1);
  });

  it("keeps every gyrocopter frame's rotor tips off its sides", () => {
    for (const name of ['gyro', 'gyroHit']) {
      const { frameWidth, frameHeight, frames } = LAKE_SPRITES[name];
      const sprite = lakeSprite(name);
      for (let frame = 0; frame < frames; frame++) {
        const left = frame * frameWidth;
        const sides = [
          ...paintedIn(sprite, [left, 0, left + 1, frameHeight]),
          ...paintedIn(sprite, [left + frameWidth - 1, 0, left + frameWidth, frameHeight]),
        ];
        expect(sides, `${name} ${frame}`).toEqual([]);
      }
    }
  });

  it('spins the rotor along its own tilt, never standing it on end', () => {
    const { frameWidth } = LAKE_SPRITES.gyro;
    const blade = paintedIn(lakeSprite('gyro'), [2 * frameWidth, 0, 3 * frameWidth, 12]);

    expect(span(blade.map(([x]) => x))).toBeGreaterThan(span(blade.map(([, y]) => y)));
  });

  it('thins the wake out at its end instead of stopping it on a straight cut', () => {
    const wake = lakeSprite('wake');
    const column = (x) => paintedIn(wake, [x, 0, x + 1, wake.height]).length;

    expect(column(0) + column(2)).toBeLessThan(column(30));
  });

  it("ends the longboat's naga snout and stern curl, and the engine boat's bow, not on a straight cut", () => {
    const isOutline = ([red, green, blue]) => red + green + blue < 120;
    for (const file of ['longboat.png', 'speedboat.png', 'speedboat-wreck.png']) {
      const boat = art('sprites/boats', file);
      for (const x of [0, boat.width - 1]) {
        const edge = paintedIn(boat, [x, 0, x + 1, boat.height]);

        expect(edge.length, `${file} column ${x}`).toBeLessThanOrEqual(3);
        expect(paintedIn(boat, [x, 0, x + 1, boat.height], isOutline), file).toEqual(edge);
      }
    }
  });
});
