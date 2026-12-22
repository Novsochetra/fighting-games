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

const CAPPED = BOKOR.tileKits.filter((kit) => kit.caps);

describe.each(CAPPED)('$name’s cap', ({ name }) => {
  const cap = read(`cap-${name}.png`);
  const mortar = read(`block-${name}.png`).colorKey(...MORTAR);

  it('is one row of cells: a middle of 32, a left end, and a right and a lone end a column wider', () => {
    expect(cap.width).toBe(58);
    expect([CELL, CELL * 2]).toContain(cap.height);
  });

  it('paints only in the colours of its zone’s own kit', () => {
    const palette = colorsOf(read(`kit-${name}.png`), (alpha) => alpha === 255);
    const painted = colorsOf(cap, (alpha) => alpha === 255);

    expect([...painted].filter((color) => !palette.has(color))).toEqual([]);
  });

  // the wall's border runs on into the cap's outline, so both are the block tile's mortar
  it('tops its middle with the block tile’s mortar, and fills it whole', () => {
    const middle = [...Array(32).keys()];

    expect(middle.every((x) => cap.colorKey(x, 0) === mortar)).toBe(true);
    expect(middle.every((x) => cap.alpha(x, CELL - 1) === 255)).toBe(true);
  });

  it('rounds the outer corner of every end, and outlines each end’s side in the mortar', () => {
    const corners = [32, 48, 49, 57];
    const sides = [32, 48, 49, 57];

    expect(corners.map((x) => cap.alpha(x, 0))).toEqual([0, 0, 0, 0]);
    expect(sides.every((x) => cap.colorKey(x, CELL - 1) === mortar)).toBe(true);
  });
});

// a grass block is laid over a whole cell and the column past it, its outline on the wall's border
describe('Chapel Heath’s cap', () => {
  const cap = read('cap-bk-heath.png');
  const mortar = read('block-bk-heath.png').colorKey(...MORTAR);

  it('carries one grass block under it, outlined all round, its corners cut back', () => {
    const top = [...Array(CELL + 1).keys()].map((x) => [x, CELL]);
    const sides = [...Array(CELL).keys()].flatMap((y) => [
      [0, CELL + y],
      [CELL, CELL + y],
    ]);
    const cut = [
      [1, CELL + 1],
      [CELL - 1, CELL + 1],
      [1, CELL * 2 - 1],
      [CELL - 1, CELL * 2 - 1],
    ];

    expect([...top, ...sides, ...cut].every(([x, y]) => cap.colorKey(x, y) === mortar)).toBe(true);
    expect(cap.alpha(CELL + 1, CELL)).toBe(0);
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
