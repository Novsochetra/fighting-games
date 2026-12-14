import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { BOKOR } from '../../../src/data/backdrops/bokor.js';
import { CLIFF_ROAD } from '../../../src/data/missions/specs/18-bokor-road.js';
import { CELL, MORTAR } from '../../../src/render/tiles/block-sheet.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const FOLDER = new URL('../../../assets/backdrops/bokor/', import.meta.url);
const read = (file) => readPngAlpha(fileURLToPath(new URL(file, FOLDER)));

function colorsOf(image, keep) {
  const colors = new Set();
  for (let y = 0; y < image.height; y++) {
    for (let x = 0; x < image.width; x++) {
      if (keep(image.alpha(x, y))) {
        colors.add(image.colorKey(x, y));
      }
    }
  }

  return colors;
}

describe('Cliff Road’s block tile', () => {
  const tile = read('block-bk-road.png');
  const mortar = tile.colorKey(...MORTAR);

  it('is one opaque tile of four courses, 32 x 32', () => {
    expect([tile.width, tile.height]).toEqual([32, 32]);
    expect(BOKOR.tileKits.find((kit) => kit.name === 'bk-road').blocks).toBe(true);
    expect([...colorsOf(tile, (alpha) => alpha < 255)]).toEqual([]);
  });

  it('paints only in the colours of the road’s own kit, so it keeps the zone’s grade', () => {
    const palette = colorsOf(read('kit-bk-road.png'), (alpha) => alpha === 255);
    const painted = colorsOf(tile, () => true);

    expect([...painted].filter((color) => !palette.has(color))).toEqual([]);
  });

  // the border drawn round the wall reads the mortar at MORTAR, and a top edge of the ground falls on
  // a cell's first row, so every course must start on one unbroken line of it
  it('starts every course on one unbroken mortar line', () => {
    for (let y = 0; y < tile.height; y += CELL) {
      const row = [...Array(tile.width).keys()].map((x) => tile.colorKey(x, y));
      expect(row.every((color) => color === mortar)).toBe(true);
    }
  });

  // a brick whose face is the colour of the shaded row over the mortar loses that row, and its foot
  // reads a pixel lower than its neighbours'
  it('shades the foot of every brick in one colour that no face has', () => {
    const across = (y) => [...Array(tile.width).keys()].map((x) => tile.colorKey(x, y));
    const brick = (color) => color !== mortar;

    for (let y = CELL - 1; y < tile.height; y += CELL) {
      const feet = new Set(across(y).filter(brick));
      const [foot] = feet;

      expect(feet.size).toBe(1);
      expect(across(y - 1).filter(brick)).not.toContain(foot);
    }
  });
});

describe('Cliff Road', () => {
  const onCells = (...values) => values.every((value) => value % CELL === 0);

  it('stands every walk line and block edge on the block tile’s cells', () => {
    // the first point only starts the height table, well before the road is seen
    const [, ...edges] = CLIFF_ROAD.ground;
    expect(edges.every(([x, height]) => onCells(x, height))).toBe(true);
    expect(CLIFF_ROAD.blocks.every((block) => onCells(...block))).toBe(true);

    const decks = CLIFF_ROAD.platforms.filter((deck) => deck.kind === 'tile');
    const sides = decks.map(({ at, width, rise = 0, top = 0, depth = 0 }) => [
      at,
      width,
      rise,
      top,
      depth,
    ]);
    expect(sides.every((values) => onCells(...values))).toBe(true);
  });
});
