import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { BANTEAY_CHHMAR } from '../../../src/art/painted-themes/banteay-chhmar.js';
import {
  BANTEAY_CHHMAR_BACK_TEXTURES,
  BANTEAY_CHHMAR_KITS,
} from '../../../src/data/backdrops/banteay-chhmar-kits.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const FOLDER = join(import.meta.dirname, '../../../assets/backdrops/banteay-chhmar');
const TILE = 16;
const FILL_ROW = 3;
const SCREEN = 384;
const MAT_ROWS = { tops: 1, ledges: 3, treads: 4 };
const END_BANDS = 4;

const readPart = (part, name) => readPngAlpha(join(FOLDER, `${part}-${name}.png`));

const alphasOf = (image, { x = 0, y = 0, width, height }) =>
  Array.from({ length: width * height }, (_, i) =>
    image.alpha(x + (i % width), y + Math.floor(i / width)),
  );

const isOpaque = (image, box) => alphasOf(image, box).every((alpha) => alpha === 255);

it('each stone of Banteay Chhmar has a strip kit of its own, and so does the dry lake’s bed', () => {
  expect(BANTEAY_CHHMAR_KITS.map(({ name }) => name).sort()).toEqual([
    'bc-baray',
    'bc-bed',
    'bc-cause',
    'bc-gallery',
    'bc-heart',
    'bc-sanct',
    'bc-yard',
  ]);
});

describe.each(BANTEAY_CHHMAR_KITS)('the strip kit $name', ({ name, shade, backTone }) => {
  it('has its shades among its road’s own', () => {
    expect(BANTEAY_CHHMAR.ground.kitShades[shade]).toBeDefined();
    expect(BANTEAY_CHHMAR.ground.kitShades[backTone]).toBeDefined();
  });

  it('is laid from a whole tile of its material, too wide to come round on one screen', () => {
    const fill = readPart('fill', name);

    expect([fill.width % TILE, fill.height % TILE]).toEqual([0, 0]);
    expect(fill.width).toBeGreaterThanOrEqual(SCREEN);
    expect(isOpaque(fill, fill)).toBe(true);
  });

  it('keeps cells of that material in its atlas, for a ride and a block that falls', () => {
    const atlas = readPart('kit', name);

    expect([atlas.width, atlas.height]).toEqual([128, 176]);
    expect(isOpaque(atlas, { y: FILL_ROW * TILE, width: 128, height: TILE })).toBe(true);
  });

  it('hangs a strip on the grid that ends with its longest tip, as tips are what a low gap keeps', () => {
    const fringe = readPart('fringe', name);
    const foot = alphasOf(fringe, { y: fringe.height - 2, width: fringe.width, height: 2 });

    expect(fringe.width % TILE).toBe(0);
    expect(fringe.width).toBeGreaterThanOrEqual(SCREEN);
    expect(fringe.height).toBeLessThanOrEqual(48);
    expect(foot.some((alpha) => alpha > 0)).toBe(true);
  });

  it('brings long runs whose tops have no hole along the line a hero walks', () => {
    const mat = readPart('mat', name);

    expect([mat.width % TILE, mat.height]).toEqual([0, 6 * TILE]);
    expect(mat.width).toBeGreaterThanOrEqual(SCREEN);
    Object.values(MAT_ROWS).forEach((row) => {
      expect(isOpaque(mat, { y: row * TILE, width: mat.width, height: 1 })).toBe(true);
    });
  });
});

describe.each(BANTEAY_CHHMAR_KITS.filter(({ ends }) => ends))('the open ends of $name', (kit) => {
  it('are its strip four times over, clear where a run begins', () => {
    const [ends, fringe] = [readPart('ends', kit.name), readPart('fringe', kit.name)];
    const first = { width: 1, height: fringe.height };

    expect([ends.width, ends.height]).toEqual([fringe.width, fringe.height * END_BANDS]);
    expect(alphasOf(ends, first).every((alpha) => alpha === 0)).toBe(true);
  });
});

it.each(BANTEAY_CHHMAR_BACK_TEXTURES)('the back wall %s is whole, and a hall wide', (name) => {
  const wall = readPngAlpha(join(FOLDER, `${name}.png`));

  expect(wall.width % TILE).toBe(0);
  expect(wall.width).toBeGreaterThanOrEqual(SCREEN);
  expect(isOpaque(wall, wall)).toBe(true);
});
