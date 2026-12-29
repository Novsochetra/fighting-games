import { describe, expect, it } from 'vitest';
import { RENDER_SCALE } from '../../../src/config.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { GONG_BEARER } from '../../../src/data/enemies/types/gong-bearer.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { lowestRow, readSheet } from '../../support/sheet-cells.js';

const type = GONG_BEARER.gongman;
// how far over the feet line a frame's lowest pixel may lie: a thrown man and a hop
const LIFTED = { ko: 14, hop: 8 };

const framesOf = ({ strips }) =>
  Object.entries(strips).flatMap(([strip, { frames }]) =>
    Array.from({ length: frames }, (_, frame) => ({ strip, frame })),
  );

function paintedColumns({ image, cell }, [top, bottom]) {
  const columns = [];
  for (let y = top; y <= bottom; y++) {
    for (let x = 0; x < cell.width; x++) {
      if (image.alpha(cell.left + x, cell.top + y) > 0) {
        columns.push(x);
      }
    }
  }

  return columns;
}

describe("the Gong Bearer's sheet", () => {
  const { sprite, image, cellOf } = readSheet('gongman');

  it('stands him on his feet line, whole inside each frame', () => {
    for (const { strip, frame } of framesOf(sprite)) {
      const cell = cellOf(strip, frame);
      const over = sprite.feetY - lowestRow(image, cell);
      const columns = paintedColumns({ image, cell }, [0, cell.height - 1]);

      expect(over, `${strip} ${frame}`).toBeGreaterThanOrEqual(0);
      expect(over, `${strip} ${frame}`).toBeLessThanOrEqual(LIFTED[strip] ?? 0);
      expect(Math.min(...columns), `${strip} ${frame}`).toBeGreaterThan(0);
      expect(Math.max(...columns), `${strip} ${frame}`).toBeLessThan(cell.width - 1);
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

  it.each(['gongSwing', 'gongShove'])('reaches as far as %s strikes', (id) => {
    const { strip = 'attack', hitbox, frameAt } = ENEMY_MOVES[id];
    const [ahead, top, width, height] = hitbox;
    const cell = cellOf(strip, sprite.strips[strip].strike);
    const rows = [top + height, top].map((up) =>
      Math.round(sprite.feetY + up * type.scale * RENDER_SCALE),
    );
    const columns = paintedColumns({ image, cell }, rows.reverse());
    const reach = (Math.max(...columns) + 1 - sprite.feetX) / RENDER_SCALE;

    expect((ahead + width) * type.scale).toBeLessThanOrEqual(reach + 3);
    expect((ahead + width) * type.scale).toBeGreaterThan(reach - 6);
    expect(frameAt).toHaveLength(sprite.strips[strip].frames);
  });
});

describe('the Gong Bearer', () => {
  it('is the stand-in no more, and the strongest raider of the road', () => {
    expect(ENEMY_TYPES.gongman).toEqual(type);
    expect(type.hp).toBeGreaterThan(Math.max(ENEMY_TYPES.oarsman.hp, ENEMY_TYPES.prow.hp));
    expect(type.speed).toBeLessThan(0.6);
  });

  it('strikes the gong on the strokes of its strip', () => {
    const { strokes, frameAt, strip } = ENEMY_MOVES.gongBeat;
    const { sprite } = readSheet('gongman');

    expect(strip).toBe('beat');
    expect(frameAt).toHaveLength(sprite.strips.beat.frames);
    expect(strokes.map((tick) => frameAt.indexOf(tick))).toEqual([2, 5, 8]);
  });
});
