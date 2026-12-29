import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { PHNOM_BANAN } from '../../../src/art/painted-themes/phnom-banan.js';
import {
  PHNOM_BANAN_BACK_TEXTURES,
  PHNOM_BANAN_KITS,
} from '../../../src/data/backdrops/phnom-banan-kits.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const FOLDER = join(import.meta.dirname, '../../../assets/backdrops/phnom-banan');
const TILE = 16;
const FILL_ROW = 3;
const SCREEN = 384;
const VIEW = 216;
const MAT_ROWS = { tops: 1, ledges: 3, treads: 4 };

const readPicture = (name) => readPngAlpha(join(FOLDER, `${name}.png`));
const readPart = (part, name) => readPicture(`${part}-${name}`);

const alphasOf = (image, { x = 0, y = 0, width, height }) =>
  Array.from({ length: width * height }, (_, i) =>
    image.alpha(x + (i % width), y + Math.floor(i / width)),
  );

const isOpaque = (image, box) => alphasOf(image, box).every((alpha) => alpha === 255);

it('each zone of Phnom Banan has a strip kit of its own', () => {
  expect(PHNOM_BANAN_KITS.map(({ name }) => name)).toEqual([
    'pb-bank',
    'pb-shore',
    'pb-bridge',
    'pb-stair',
    'pb-shrine',
    'pb-deep',
    'pb-summit',
  ]);
});

describe.each(PHNOM_BANAN_KITS)('the strip kit $name', ({ name, shade, backTone }) => {
  it('has its shades among its road’s own', () => {
    expect(PHNOM_BANAN.ground.kitShades[shade]).toBeDefined();
    expect(PHNOM_BANAN.ground.kitShades[backTone]).toBeDefined();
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

// painted for one hollow, laid once from its left end
const FITTED = PHNOM_BANAN_BACK_TEXTURES.filter((name) => /^(pb-shore|st)-/.test(name));
const TILED = PHNOM_BANAN_BACK_TEXTURES.filter((name) => !FITTED.includes(name));

it.each(FITTED)('the back wall %s, painted for its hollow, has no hole', (name) => {
  const wall = readPicture(name);

  expect(isOpaque(wall, wall)).toBe(true);
});

it.each(TILED)('the back wall %s has no hole and fills a screen', (name) => {
  const wall = readPicture(name);

  expect(wall.width).toBeGreaterThanOrEqual(SCREEN);
  expect(wall.height).toBeGreaterThanOrEqual(192);
  expect(isOpaque(wall, wall)).toBe(true);
});

// they turn wet and dark where the water stands, so a tile that came round within the view would show
// a second waterline up the bank
it.each(['pb-bank', 'pb-shore', 'pb-bridge', 'pb-shrine'])(
  'the material of %s is taller than the view',
  (name) => {
    expect(readPart('fill', name).height).toBeGreaterThanOrEqual(VIEW);
  },
);
