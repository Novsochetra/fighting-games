import { describe, expect, it } from 'vitest';
import { RENDER_SCALE } from '../../../src/config.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { HANGER_RAIDERS } from '../../../src/data/enemies/types/hanger-raider.js';
import { lowestRow, readSheet } from '../../support/sheet-cells.js';

// how far over the feet line a strip's lowest pixel may lie: a leg's lift, a leap, a somersault
const LIFTED = {
  walk: 6,
  ko: 14,
  turn: 40,
  land: 1,
  hop: 6,
  drop: 6,
  hang: 1,
  climb: 10,
  flip: 24,
  getup: 1,
};
const STRIKES = { hangerHook: ['attack', 5], hangerCross: ['cross', 4], hangerPull: ['pull', 5] };

const framesOf = ({ strips }) =>
  Object.entries(strips).flatMap(([strip, { frames }]) =>
    Array.from({ length: frames }, (_, frame) => ({ strip, frame })),
  );

function pixelsOf(image, { left, top, width, height }) {
  return Array.from({ length: width * height }, (_, i) => ({
    x: i % width,
    y: Math.floor(i / width),
  })).filter(({ x, y }) => image.alpha(left + x, top + y) > 0);
}

describe("the Roof Hanger's sheet", () => {
  const { sprite, image, cellOf } = readSheet('hanger');

  it('stands him on his feet line, whole inside each frame', () => {
    for (const { strip, frame } of framesOf(sprite)) {
      const cell = cellOf(strip, frame);
      const over = sprite.feetY - lowestRow(image, cell);
      const touches = pixelsOf(image, cell).some(
        ({ x, y }) => x === 0 || y === 0 || x === cell.width - 1 || y === cell.height - 1,
      );

      expect(touches, `${strip} ${frame}`).toBe(false);
      expect(over, `${strip} ${frame}`).toBeGreaterThanOrEqual(0);
      expect(over, `${strip} ${frame}`).toBeLessThanOrEqual(LIFTED[strip] ?? 0);
    }
  });

  it('is drawn in hard edges and sixteen colors', () => {
    const colors = new Set();
    const alphas = new Set();
    for (let y = 0; y < image.height; y++) {
      for (let x = 0; x < image.width; x++) {
        const alpha = image.alpha(x, y);
        alphas.add(alpha);
        if (alpha) {
          colors.add(image.rgb(x, y).join());
        }
      }
    }

    expect([...alphas].sort()).toEqual([0, 255]);
    expect(colors.size).toBeLessThanOrEqual(16);
  });

  it.each(Object.entries(STRIKES))('strikes with %s no further than he is drawn', (id, spot) => {
    const [ahead, , width] = ENEMY_MOVES[id].hitbox;
    const painted = pixelsOf(image, cellOf(...spot)).map(({ x }) => x + 1 - sprite.feetX);
    const reach = Math.max(...painted) / RENDER_SCALE;

    expect(ahead + width).toBeLessThanOrEqual(reach + 3);
    expect(ahead + width).toBeGreaterThan(reach - 6);
  });

  it('has every strip his moves and his type play', () => {
    const { attackMove, lungeMove, dropStrip, airStrip, strips } = HANGER_RAIDERS.hanger;
    const moves = [attackMove, lungeMove, ENEMY_MOVES[attackMove].then, 'hangerFlip'];
    const named = moves.map((id) => ENEMY_MOVES[id].strip);

    for (const strip of [...named, dropStrip, airStrip, strips.hangerSlam]) {
      expect(sprite.strips[strip], strip).toBeDefined();
    }
  });
});
