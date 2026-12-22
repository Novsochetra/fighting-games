import { describe, expect, it } from 'vitest';
import { RENDER_SCALE } from '../../../src/config.js';
import { STONE_BOSSES } from '../../../src/data/enemies/types/stone-bosses.js';
import { SINGHA_MOVES } from '../../../src/data/enemies/moves/singha-moves.js';
import { blobsOf, lowestRow, readSheet } from '../../support/sheet-cells.js';

const LIONS = ['singha', 'singhaMoss'];
const MOST_COLORS = 32;
const EYE_LIGHT = '255,206,72';
// a hole in a lion no bigger than this is a joint that opened, not the space between two legs
const SMALLEST_GAP = 13;
// each blow with the frames it strikes on, and how far past the paw it may still catch a hero, in a
// fighter's own units
const BLOWS = { lionPaw: [3], lionSlam: [5], lionRoots: [5, 6], lionPounce: [8, 9] };
const GRACE = 3;

function framesOf({ sprite, cellOf }, strips = Object.keys(sprite.strips)) {
  return strips.flatMap((strip) =>
    Array.from({ length: sprite.strips[strip].frames }, (_, frame) => ({
      name: `${strip} ${frame}`,
      cell: cellOf(strip, frame),
    })),
  );
}

const isPainted = (image, cell, x, y) => image.alpha(cell.left + x, cell.top + y) > 0;

// the painted columns of a frame's row, `row` counted from the cell's top
const paintedIn = (image, cell, row) =>
  Array.from({ length: cell.width }, (_, x) => x).filter((x) => isPainted(image, cell, x, row));

function colorsOf(image, cell) {
  const colors = new Set();
  for (let y = 0; y < cell.height; y++) {
    for (const x of paintedIn(image, cell, y)) {
      colors.add(image.rgb(cell.left + x, cell.top + y).join());
    }
  }

  return colors;
}

function outlineChange(image, first, second) {
  let changed = 0;
  for (let y = 0; y < first.height; y++) {
    for (let x = 0; x < first.width; x++) {
      changed += isPainted(image, first, x, y) === isPainted(image, second, x, y) ? 0 : 1;
    }
  }

  return changed;
}

const countRuns = (columns) => columns.filter((x, i) => x !== columns[i - 1] + 1).length;

describe.each(LIONS)("the Lion Pair's sheet: %s", (id) => {
  const sheet = readSheet(id);
  const { sprite, image, cellOf } = sheet;

  // a boss's feet are drawn two sheet pixels under its feet line; a frame off the ground is drawn on
  // it too, as the leap itself carries the lion
  it('stands every frame on its feet line', () => {
    for (const { name, cell } of framesOf(sheet)) {
      expect(lowestRow(image, cell), name).toBe(sprite.feetY + 2);
    }
  });

  it('keeps its hind paws where they stand while it breathes, flinches, roars and reels', () => {
    for (const { name, cell } of framesOf(sheet, ['idle', 'hurt', 'roar', 'stone', 'dazed'])) {
      const [hindmost] = paintedIn(image, cell, sprite.feetY + 2);
      expect(hindmost, name).toBeGreaterThanOrEqual(67);
      expect(hindmost, name).toBeLessThanOrEqual(76);
    }
  });

  // the far hind paw is half hidden behind the near forepaw, and may touch it
  it('stands on four paws, its two hind ones apart', () => {
    const cell = cellOf('idle', 0);
    expect(countRuns(paintedIn(image, cell, sprite.feetY + 2))).toBeGreaterThanOrEqual(3);
  });

  it('shows no speck of sky through a joint as it walks', () => {
    const clear = { ...image, alpha: (x, y) => 255 - image.alpha(x, y) };
    for (const { name, cell } of framesOf(sheet, ['idle', 'walk'])) {
      const holes = blobsOf(clear, cell, () => true).map(({ count }) => count);
      expect(Math.min(...holes), name).toBeGreaterThanOrEqual(SMALLEST_GAP);
    }
  });

  it('strikes no further than its paw is drawn', () => {
    for (const [blow, frames] of Object.entries(BLOWS)) {
      const { strip, hitbox } = SINGHA_MOVES[blow];
      for (const frame of frames) {
        const cell = cellOf(strip, frame);
        const rows = Array.from({ length: cell.height }, (_, row) => paintedIn(image, cell, row));
        const paw = Math.max(...rows.flat()) - sprite.feetX;
        const reach = (hitbox[0] + hitbox[2] - GRACE) * RENDER_SCALE * sprite.density;
        expect(reach, `${blow} ${frame}`).toBeLessThanOrEqual(paw);
      }
    }
  });

  it('walks on, some of its paws on the ground in every frame', () => {
    const steps = framesOf(sheet, ['walk']);
    steps.forEach(({ name, cell }, i) => {
      const next = steps[(i + 1) % steps.length].cell;
      expect(paintedIn(image, cell, sprite.feetY).length, name).toBeGreaterThan(40);
      expect(outlineChange(image, cell, next), name).toBeGreaterThan(300);
    });
  });

  it('is painted in one small palette', () => {
    const colors = framesOf(sheet).flatMap(({ cell }) => [...colorsOf(image, cell)]);
    expect(new Set(colors).size).toBeLessThanOrEqual(MOST_COLORS);
  });

  // the point lies between its jaws: its head is drawn over it and under it
  it('roars its rings out of its open jaws', () => {
    const { mouth } = STONE_BOSSES[id];
    const unit = RENDER_SCALE * sprite.density;
    const x = sprite.feetX + Math.round(mouth.ahead * unit);
    const y = sprite.feetY - Math.round(mouth.up * unit);
    const near = Array.from({ length: 10 }, (_, i) => i + 1);
    for (const { name, cell } of framesOf(sheet, ['roar']).slice(3, 8)) {
      expect(
        near.some((up) => isPainted(image, cell, x, y - up)),
        name,
      ).toBe(true);
      expect(
        near.some((down) => isPainted(image, cell, x, y + down)),
        name,
      ).toBe(true);
    }
  });

  // it goes to stone where it stands and ends whole: the statue has the living lion's very outline
  it('turns to stone in its own shape, its eyes going out', () => {
    const [awake, ...climbing] = framesOf(sheet, ['stone']).slice(0, 6);
    for (const { name, cell } of climbing) {
      expect(outlineChange(image, awake.cell, cell), name).toBe(0);
    }

    expect(colorsOf(image, awake.cell)).toContain(EYE_LIGHT);
    expect(colorsOf(image, cellOf('stone', 5))).not.toContain(EYE_LIGHT);
  });
});
