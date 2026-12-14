import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { BOKOR } from '../../../src/data/backdrops/bokor.js';
import { CELLARS } from '../../../src/data/missions/specs/18-bokor-cellars.js';
import { CHAPEL_HEATH } from '../../../src/data/missions/specs/18-bokor-heath.js';
import { CLIFF_ROAD } from '../../../src/data/missions/specs/18-bokor-road.js';
import { ROOF_TERRACE } from '../../../src/data/missions/specs/18-bokor-roof.js';
import { HOTEL_TERRACES } from '../../../src/data/missions/specs/18-bokor-terraces.js';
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

const KITS = BOKOR.tileKits.filter((kit) => kit.blocks);
const ZONES = [CLIFF_ROAD, CHAPEL_HEATH, HOTEL_TERRACES, CELLARS, ROOF_TERRACE];

it('lays every zone of Bokor from a block tile', () => {
  expect(KITS.map((kit) => kit.name).sort()).toEqual(ZONES.map((zone) => zone.tiles).sort());
});

describe.each(KITS)('$name’s block tile', ({ name }) => {
  const tile = read(`block-${name}.png`);
  const mortar = tile.colorKey(...MORTAR);

  it('is one opaque tile of four courses, 32 high and two bricks wide', () => {
    expect(tile.height).toBe(32);
    expect([32, 64]).toContain(tile.width);
    expect([...colorsOf(tile, (alpha) => alpha < 255)]).toEqual([]);
  });

  it('paints only in the colours of its zone’s own kit, so it keeps the zone’s grade', () => {
    const palette = colorsOf(read(`kit-${name}.png`), (alpha) => alpha === 255);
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

describe.each(ZONES)('$label', (zone) => {
  const onCells = (...values) => values.every((value) => value % CELL === 0);

  it('stands every walk line and block edge on the block tile’s cells', () => {
    // the first point only starts the height table, well before the zone is seen
    const [, ...edges] = zone.ground;
    expect(edges.every(([x, height]) => onCells(x, height))).toBe(true);
    expect((zone.blocks ?? []).every((block) => onCells(...block.slice(0, 4)))).toBe(true);

    const decks = (zone.platforms ?? []).filter((deck) => deck.kind === 'tile');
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
