import { existsSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { PAINTED_THEMES } from '../../../src/art/painted-themes/index.js';
import { PAINTED_BACKDROPS } from '../../../src/data/backdrops/index.js';
import { PHNOM_DA_KITS } from '../../../src/data/backdrops/phnom-da-kits.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const BACKDROPS = join(import.meta.dirname, '../../../assets/backdrops');
const TILE = 16;
const FILL_ROW = 3;
// its floors and its vault are one painting over its tiles, whose own cells show nothing
// (neak-pean-kits.test.js)
const PAINTED_OVER = 'np-drain';
// a long top (`mat-` in a kit that says `mat`) is its lips and tops alone, or every run and both sides
// below them (strip-tops.js)
const LONG_TOPS = [TILE * 2, TILE * 6];

const STRIP_KITS = Object.entries(PAINTED_BACKDROPS).flatMap(([theme, { folder, tileKits }]) =>
  (tileKits ?? [])
    .filter((kit) => kit.strip)
    .map((kit) => ({ ...kit, theme, read: (part) => readPart(folder, part, kit.name) })),
);

function readPart(folder, part, name) {
  const path = join(BACKDROPS, folder, `${part}-${name}.png`);

  return existsSync(path) ? readPngAlpha(path) : null;
}

const isOpaque = (image, { x, y, width, height }) =>
  Array.from({ length: width * height }, (_, i) =>
    image.alpha(x + (i % width), y + Math.floor(i / width)),
  ).every((alpha) => alpha === 255);

it('Phnom Da has a strip kit for each of its zones, one for the old sluice and two for bare cave rock', () => {
  expect(PHNOM_DA_KITS.map(({ name }) => name)).toEqual([
    'pd-fields',
    'pd-sluice',
    'pd-village',
    'pd-cut',
    'pd-cave',
    'pd-cave-rock',
    'pd-cave-silt',
    'pd-terrace',
    'pd-court',
  ]);
});

describe.each(STRIP_KITS)('the strip kit $name', (kit) => {
  const { name, theme, shade, backTone, tops, fringe: hangs, mat, read } = kit;

  it('has its shades among its road’s own', () => {
    const { kitShades } = PAINTED_THEMES[theme].ground;

    expect(kitShades[shade]).toBeDefined();
    expect(kitShades[backTone]).toBeDefined();
  });

  it('is laid from a whole tile of its material, on the grid of its cells', () => {
    const fill = read('fill');
    const all = { x: 0, y: 0, width: fill.width, height: fill.height };

    expect(fill.width % TILE).toBe(0);
    expect(fill.height % TILE).toBe(0);
    expect(isOpaque(fill, all)).toBe(name !== PAINTED_OVER);
  });

  it('keeps cells of that material in its atlas, for a ride and a block that falls', () => {
    const atlas = read('kit');
    const cells = { x: 0, y: FILL_ROW * TILE, width: 128, height: TILE };

    expect([atlas.width, atlas.height]).toEqual([128, 176]);
    expect(isOpaque(atlas, cells)).toBe(name !== PAINTED_OVER);
  });

  it('covers the walk line in every column of a long top, give or take a pixel', () => {
    const turf = read(mat ? 'mat' : 'top');
    if (!turf) {
      expect(tops).toBe(false);

      return;
    }

    expect(turf.width % TILE).toBe(0);
    expect(LONG_TOPS).toContain(turf.height);
    expect(isOpaque(turf, { x: 0, y: TILE + 1, width: turf.width, height: 1 })).toBe(true);
  });

  it('hangs a strip on the grid that ends with its longest tip, as tips are what a low gap keeps', () => {
    const fringe = read('fringe');
    if (!fringe) {
      expect(hangs).toBe(false);

      return;
    }

    const foot = Array.from({ length: fringe.width * 2 }, (_, i) =>
      fringe.alpha(i % fringe.width, fringe.height - 1 - Math.floor(i / fringe.width)),
    );

    expect(fringe.width % TILE).toBe(0);
    expect(fringe.height).toBeLessThanOrEqual(48);
    expect(foot.some((alpha) => alpha > 0)).toBe(true);
  });
});
