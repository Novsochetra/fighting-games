import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { TA_PROHM } from '../../../src/data/missions/specs/15-ta-prohm.js';
import { CELL, MORTAR } from '../../../src/render/tiles/block-sheet.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const FOLDER = new URL('../../../assets/backdrops/ta-prohm/', import.meta.url);
const read = (file) => readPngAlpha(fileURLToPath(new URL(file, FOLDER)));
const upTo = (count) => [...Array(count).keys()];

const COURSE = CELL * 2;
const CAP_ENDS = 26;

describe.each(TA_PROHM.zones)('$label’s block tile', ({ tiles }) => {
  const tile = read(`block-${tiles}.png`);
  const mortar = tile.colorKey(...MORTAR);

  it('is opaque, and whole cells both ways so it repeats without a seam', () => {
    expect([tile.width % CELL, tile.height % COURSE]).toEqual([0, 0]);
    for (const y of upTo(tile.height)) {
      expect(upTo(tile.width).every((x) => tile.alpha(x, y) === 255)).toBe(true);
    }
  });

  it('starts every course of bricks on one unbroken mortar line', () => {
    for (let y = 0; y < tile.height; y += COURSE) {
      expect(upTo(tile.width).every((x) => tile.colorKey(x, y) === mortar)).toBe(true);
    }
  });

  it('starts every joint on a cell, and never stands one over the next', () => {
    const jointsOf = (top) =>
      upTo(tile.width).filter((x) =>
        upTo(COURSE).every((row) => tile.colorKey(x, top + row) === mortar),
      );
    const courses = upTo(tile.height / COURSE).map((course) => jointsOf(course * COURSE));

    courses.forEach((joints, course) => {
      const below = courses[(course + 1) % courses.length];

      expect(joints.length).toBeGreaterThan(0);
      expect(joints.every((x) => x % CELL === 0)).toBe(true);
      expect(joints.filter((x) => below.includes(x))).toEqual([]);
    });
  });
});

describe.each(TA_PROHM.zones)('$label’s cap', ({ tiles }) => {
  const cap = read(`cap-${tiles}.png`);
  const middle = cap.width - CAP_ENDS;

  it('is one row of cells, its middle whole cells long and opaque', () => {
    expect([cap.height, middle % CELL]).toEqual([CELL, 0]);
    for (const y of upTo(CELL)) {
      expect(upTo(middle).every((x) => cap.alpha(x, y) === 255)).toBe(true);
    }
  });

  it('rounds the outer corner of every end', () => {
    const corners = [middle, middle + 16, middle + 17, middle + 25];

    expect(corners.map((x) => cap.alpha(x, 0))).toEqual([0, 0, 0, 0]);
  });
});
