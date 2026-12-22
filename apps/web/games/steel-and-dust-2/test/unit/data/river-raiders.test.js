import { describe, expect, it } from 'vitest';
import { RENDER_SCALE } from '../../../src/config.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { RIVER_RAIDERS } from '../../../src/data/enemies/types/river-raiders.js';
import { lowestRow, readSheet } from '../../support/sheet-cells.js';

const kinds = Object.keys(RIVER_RAIDERS);
const HANGS_LOWER = { poler: ['hop', 'vault'] };
// a leg's lift and a leap's: how far over the feet line a frame's lowest pixel may lie
const LIFTED = { walk: 4, ko: 34, hop: 4, vault: 0 };

const framesOf = ({ strips }) =>
  Object.entries(strips).flatMap(([strip, { frames }]) =>
    Array.from({ length: frames }, (_, frame) => ({ strip, frame })),
  );

// how far ahead of the feet the frame is painted between two heights over them, in world pixels
function reachOf({ image, sprite, cell }, [low, high]) {
  let reach = 0;
  for (let y = sprite.feetY - high; y <= sprite.feetY - low; y++) {
    for (let x = sprite.feetX; x < cell.width; x++) {
      if (image.alpha(cell.left + x, cell.top + y) > 0) {
        reach = Math.max(reach, x + 1 - sprite.feetX);
      }
    }
  }

  return reach / RENDER_SCALE;
}

function touchesEdge(image, { left, top, width, height }) {
  const across = Array.from({ length: width }, (_, x) => [
    [x, 0],
    [x, height - 1],
  ]);
  const down = Array.from({ length: height }, (_, y) => [
    [0, y],
    [width - 1, y],
  ]);

  return [...across, ...down].flat().some(([x, y]) => image.alpha(left + x, top + y) > 0);
}

describe("the river raiders' sheets", () => {
  it.each(kinds)('stand the %s on his feet line, whole inside each frame', (kind) => {
    const { sprite, image, cellOf } = readSheet(kind);
    for (const { strip, frame } of framesOf(sprite)) {
      const cell = cellOf(strip, frame);
      const over = sprite.feetY - lowestRow(image, cell);
      const name = `${strip} ${frame}`;

      expect(touchesEdge(image, cell), name).toBe(false);
      expect(over, name).toBeLessThanOrEqual(LIFTED[strip] ?? 0);
      expect(over < 0, name).toBe(over < 0 && HANGS_LOWER[kind]?.includes(strip) === true);
    }
  });

  it.each(kinds)('draw the %s in hard edges and sixteen colors', (kind) => {
    const { image } = readSheet(kind);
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
});

describe("the river raiders' blows", () => {
  it.each(kinds)('strike no further than the %s is drawn to reach', (kind) => {
    const type = RIVER_RAIDERS[kind];
    const move = ENEMY_MOVES[type.attackMove];
    const { sprite, image, cellOf } = readSheet(kind);
    const [ahead, top, width, height] = move.hitbox;
    const scale = type.scale ?? 1;
    const heights = [-(top + height), -top].map((up) => Math.round(up * scale * RENDER_SCALE));
    const cell = cellOf('attack', sprite.strips.attack.strike);
    const reach = reachOf({ image, sprite, cell }, heights);

    expect((ahead + width) * scale).toBeLessThanOrEqual(reach + 3);
    expect((ahead + width) * scale).toBeGreaterThan(reach - 6);
    expect(type.range + 4).toBeLessThanOrEqual((ahead + width) * scale + 6);
  });

  it('give each a second blow for a hero just out of reach, on a strip of the sheet', () => {
    for (const { sprite, lungeMove, airStrip } of Object.values(RIVER_RAIDERS)) {
      const { strips } = ENEMY_SPRITES[sprite];
      const { strip = 'attack', frameAt } = ENEMY_MOVES[lungeMove];

      expect(strips[strip], lungeMove).toBeDefined();
      expect(frameAt?.length ?? strips[strip].frames, lungeMove).toBe(strips[strip].frames);
      expect(strips[airStrip].frames, sprite).toBe(2);
    }
  });

  it('let the vault and the chop come down as their boxes come out', () => {
    for (const id of ['poleVault', 'oarChop']) {
      const { leapAt, startup, frameAt } = ENEMY_MOVES[id];

      expect(startup - leapAt, id).toBeGreaterThanOrEqual(24);
      expect(frameAt, id).toContain(leapAt);
      expect(frameAt, id).toContain(startup);
    }
  });
});
