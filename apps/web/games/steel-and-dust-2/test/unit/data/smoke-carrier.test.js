import { describe, expect, it } from 'vitest';
import { RENDER_SCALE } from '../../../src/config.js';
import { SMOKE_CARRIER_TUNING } from '../../../src/data/smoke-carrier.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { SMOKE_CARRIER } from '../../../src/data/enemies/types/smoke-carrier.js';
import { lowestRow, readSheet } from '../../support/sheet-cells.js';

const { smoker: TYPE } = SMOKE_CARRIER;
const { sprite, image, cellOf } = readSheet('smoker');
// how far over the feet line a frame's lowest pixel may lie: thrown back through the air
const LIFTED = { ko: 12 };
const MOVES = ['smokeLob', 'smokeFan', 'smokeShove'].map((id) => ENEMY_MOVES[id]);

const framesOf = Object.entries(sprite.strips).flatMap(([strip, { frames }]) =>
  Array.from({ length: frames }, (_, frame) => ({ strip, frame })),
);

function paintedIn({ left, top, width, height }) {
  const found = [];
  for (let y = 0; y < height; y++) {
    for (let x = 0; x < width; x++) {
      if (image.alpha(left + x, top + y) > 0) {
        found.push({ x, y });
      }
    }
  }

  return found;
}

describe("the Smoke Carrier's sheet", () => {
  it('stands him on his feet line, whole inside each frame', () => {
    for (const { strip, frame } of framesOf) {
      const cell = cellOf(strip, frame);
      const over = sprite.feetY - lowestRow(image, cell);
      const atEdge = paintedIn(cell).some(
        ({ x, y }) => x === 0 || y === 0 || x === cell.width - 1 || y === cell.height - 1,
      );

      expect(atEdge, `${strip} ${frame}`).toBe(false);
      expect(over, `${strip} ${frame}`).toBeGreaterThanOrEqual(0);
      expect(over, `${strip} ${frame}`).toBeLessThanOrEqual(LIFTED[strip] ?? 0);
    }
  });

  it('is drawn in hard edges and sixteen colors', () => {
    const colors = new Set();
    const alphas = new Set();
    for (let y = 0; y < image.height; y++) {
      for (let x = 0; x < image.width; x++) {
        alphas.add(image.alpha(x, y));
        if (image.alpha(x, y)) {
          colors.add(image.rgb(x, y).join());
        }
      }
    }

    expect([...alphas].sort()).toEqual([0, 255]);
    expect(colors.size).toBeLessThanOrEqual(16);
  });

  it('has every state: breathing, eight steps, his three acts, the fall and the way up', () => {
    const counts = Object.fromEntries(
      Object.entries(sprite.strips).map(([name, { frames }]) => [name, frames]),
    );

    expect(counts).toMatchObject({ idle: 4, walk: 8, hurt: 4, ko: 9, getup: 3 });
    expect(counts[TYPE.airStrip]).toBe(2);
    expect(MOVES.map((move) => counts[move.strip])).toEqual([10, 11, 7]);
  });

  it('lies flat on the road once he is down', () => {
    const rows = paintedIn(cellOf('ko', 8)).map(({ y }) => y);

    expect(sprite.feetY - Math.min(...rows)).toBeLessThan(20 * RENDER_SCALE);
  });
});

describe("the Smoke Carrier's acts", () => {
  it('are timed on their strips, each with a tell and a follow-through', () => {
    for (const move of MOVES) {
      expect(move.frameAt).toHaveLength(sprite.strips[move.strip].frames);
      expect(move.frameAt, move.name).toContain(move.startup);
      expect(move.startup, move.name).toBeGreaterThanOrEqual(18);
      expect(move.recovery, move.name).toBeGreaterThanOrEqual(20);
    }
  });

  it('flash no warning for smoke that hurts no one, and stand braced in the wind for it', () => {
    const [lob, fan, shove] = MOVES;

    expect([lob.calm, fan.calm, shove.calm]).toEqual([true, true, undefined]);
    expect([lob.braced, fan.braced]).toEqual([true, true]);
    expect(fan.strokes.every((tick) => fan.frameAt.includes(tick))).toBe(true);
  });

  it('hurt only with the push, weakly, and no further than the fan is drawn', () => {
    const [lob, fan, shove] = MOVES;
    const [ahead, , width] = shove.hitbox;
    const tip = Math.max(
      ...paintedIn(cellOf('shove', sprite.strips.shove.strike)).map(({ x }) => x),
    );

    expect([lob.damage, fan.damage]).toEqual([0, 0]);
    expect(shove.damage).toBeLessThan(6);
    expect(shove.knockdown).toBeUndefined();
    expect(ahead + width).toBeLessThanOrEqual((tip - sprite.feetX) / RENDER_SCALE + 3);
  });

  it('are his own type, which keeps behind where the others wait', () => {
    expect(ENEMY_TYPES.smoker).toBe(TYPE);
    expect(TYPE.sprite).toBe('smoker');
    expect(SMOKE_CARRIER_TUNING.keepAway[0]).toBeGreaterThan(84);
    expect(SMOKE_CARRIER_TUNING.mostClouds).toBe(2);
  });
});
