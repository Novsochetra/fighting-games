import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { TONLE_SAP } from '../../../src/data/backdrops/tonle-sap.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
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
const isGold = ([red, green, blue]) => red > 170 && green > 110 && blue < 90;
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

  it("keeps the pool's root arch and lotus buds under the deck line", () => {
    const front = TONLE_SAP.scenes.pool.fronts.find((layer) => layer.name === 'pool-front');
    const strip = art('backdrops/tonle-sap/pool-front.png');
    const top = Math.min(...paintedIn(strip, [0, 0, strip.width, strip.height]).map(([, y]) => y));

    // the raft's pale rim runs along the three rows under the deck line
    expect(top + front.offsetY).toBeGreaterThanOrEqual(GROUND_Y + 3);
  });

  // a strip point shows at screen x + 814 - camera / 4, so a piece on the strip stays in sight for
  // longer than the open water lasts between the piers: only columns 178-280 never pass behind the
  // market pier, the forest pier's spirit house or the pool's skull pole
  it("keeps the lake's near strip to the one stretch that never passes behind a pier or the pole", () => {
    const lake = art('backdrops/tonle-sap/lake-near.png');
    const columns = paintedIn(lake, [0, 0, lake.width, lake.height]).map(([x]) => x);

    expect(Math.min(...columns)).toBeGreaterThanOrEqual(178);
    expect(Math.max(...columns)).toBeLessThanOrEqual(280);
  });

  it("leaves no gold on the Crocodile King's tail, and falls him whole", () => {
    const { frameWidth, frameHeight, strips } = ENEMY_SPRITES.crocKing;
    const sheet = art('sprites/enemies', ENEMY_SPRITES.crocKing.file);
    const box = (strip, frame) => {
      const top = strips[strip].row * frameHeight;

      return [frame * frameWidth, top, (frame + 1) * frameWidth, top + frameHeight];
    };
    const bodyOf = (strip, frame) => paintedIn(sheet, box(strip, frame));
    const height = (strip, frame) => span(bodyOf(strip, frame).map(([, y]) => y));

    for (const strip of ['walk', 'tailWhip']) {
      for (let frame = 0; frame < strips[strip].frames; frame++) {
        const xs = bodyOf(strip, frame).map(([x]) => x);
        const tail = [
          Math.min(...xs),
          box(strip, frame)[1],
          Math.min(...xs) + span(xs) / 4,
          box(strip, frame)[3],
        ];
        expect(paintedIn(sheet, tail, isGold), `${strip} ${frame}`).toEqual([]);
      }
    }

    for (const frame of [1, 2, 3]) {
      expect(height('ko', frame), `ko ${frame}`).toBeGreaterThan(0.9 * height('idle', 0));
    }

    // a knocked-out bounce rises on frame 2: on his back like the frames round it, he never flips
    const cell = (frame) =>
      paintedIn(sheet, box('ko', frame)).map(([x, y]) => [x - frame * frameWidth, y]);
    expect(cell(2)).toEqual(cell(3));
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
