import { describe, expect, it } from 'vitest';
import { RENDER_SCALE } from '../../../src/config.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { ROPE_END_UP } from '../../../src/render/fighters/drop-rope.js';
import { ROCK } from '../../../src/sim/bosses/kulen-cues.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const GAME = new URL('../../../', import.meta.url);
const RAIDERS = ['vineman', 'roller', 'macaque'];
const sheetOf = (id) =>
  readPngAlpha(new URL(`assets/sprites/enemies/${ENEMY_SPRITES[id].file}`, GAME));

function cellOf(id, strip, frame) {
  const sprite = ENEMY_SPRITES[id];

  return {
    left: frame * sprite.frameWidth,
    top: sprite.strips[strip].row * sprite.frameHeight,
    width: sprite.frameWidth,
    height: sprite.frameHeight,
  };
}

function framesOf(id) {
  const { strips } = ENEMY_SPRITES[id];

  return Object.entries(strips).flatMap(([strip, { frames }]) =>
    Array.from({ length: frames }, (_, frame) => ({ strip, frame })),
  );
}

// the painted columns of a frame's row, `row` counted from the cell's top
function paintedIn(sheet, cell, row) {
  const columns = [];
  for (let x = 0; x < cell.width; x++) {
    if (sheet.alpha(cell.left + x, cell.top + row) > 0) {
      columns.push(x);
    }
  }

  return columns;
}

function lowestRow(sheet, cell) {
  for (let y = cell.height - 1; y >= 0; y--) {
    if (paintedIn(sheet, cell, y).length) {
      return y;
    }
  }

  return -1;
}

function highestRow(sheet, cell) {
  for (let y = 0; y < cell.height; y++) {
    if (paintedIn(sheet, cell, y).length) {
      return y;
    }
  }

  return -1;
}

describe("Phnom Kulen's raiders' sheets", () => {
  for (const id of RAIDERS) {
    it(`stands the ${id} on its feet line, whole inside each frame`, () => {
      const sprite = ENEMY_SPRITES[id];
      const sheet = sheetOf(id);
      for (const { strip, frame } of framesOf(id)) {
        const cell = cellOf(id, strip, frame);
        expect(lowestRow(sheet, cell), `${strip} ${frame}`).toBe(sprite.feetY);
        expect(highestRow(sheet, cell), `${strip} ${frame}`).toBeGreaterThan(0);
        expect(paintedIn(sheet, cell, sprite.feetY)[0], `${strip} ${frame}`).toBeGreaterThan(0);
      }
    });
  }

  // the rope drawn down from the trees meets the rope in his hand on every frame he hangs on
  it("draws the Vine Raider's rope where the rope in his hand begins", () => {
    const sprite = ENEMY_SPRITES.vineman;
    const sheet = sheetOf('vineman');
    for (let frame = 0; frame < sprite.strips.rope.frames; frame++) {
      const cell = cellOf('vineman', 'rope', frame);
      const top = highestRow(sheet, cell);
      expect(paintedIn(sheet, cell, top), `rope ${frame}`).toEqual([62, 63, 64]);
      expect(top, `rope ${frame}`).toBeLessThanOrEqual(sprite.feetY - ROPE_END_UP * RENDER_SCALE);
    }
  });

  it('lets the Boulder Thrower’s rock leave from his hands at the top of the throw', () => {
    const sprite = ENEMY_SPRITES.roller;
    const sheet = sheetOf('roller');
    const cell = cellOf('roller', 'attack', sprite.strips.attack.strike);
    const x = cell.left + sprite.feetX + ROCK.release.ahead * RENDER_SCALE;
    const y = cell.top + sprite.feetY - ROCK.release.up * RENDER_SCALE;
    expect(sheet.alpha(x, y)).toBe(255);
  });
});
