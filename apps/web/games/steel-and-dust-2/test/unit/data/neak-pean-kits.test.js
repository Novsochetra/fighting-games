import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { NEAK_PEAN_KITS } from '../../../src/data/backdrops/neak-pean-kits.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const FOLDER = join(import.meta.dirname, '../../../assets/backdrops/neak-pean');
const TILE = 16;
const SCREEN = 384;
const TOP_ROWS = { tops: 1, ledges: 3, treads: 4 };
// the Conduit's floors and vault are one painting laid over its tiles (dress/cz-stone)
const PAINTED_OVER = 'np-drain';

const readPart = (part, name) => readPngAlpha(join(FOLDER, `${part}-${name}.png`));

const alphasOf = (image, { x = 0, y = 0, width, height }) =>
  Array.from({ length: width * height }, (_, i) =>
    image.alpha(x + (i % width), y + Math.floor(i / width)),
  );

const isOpaque = (image, box) => alphasOf(image, box).every((alpha) => alpha === 255);

// what every strip kit holds to is in strip-kits.test.js
describe.each(NEAK_PEAN_KITS)('the strip kit $name', ({ name, fringe: hangs }) => {
  it('is laid from a material too wide to come round on one screen', () => {
    expect(readPart('fill', name).width).toBeGreaterThanOrEqual(SCREEN);
  });

  it.runIf(name === PAINTED_OVER)('shows none of its tiles past the edge of the painting', () => {
    const fill = readPart('fill', name);
    const atlas = readPart('kit', name);
    const inside = { y: 2 * TILE, width: atlas.width, height: 3 * TILE };

    expect(alphasOf(fill, fill).every((alpha) => alpha === 0)).toBe(true);
    expect(alphasOf(atlas, inside).every((alpha) => alpha === 0)).toBe(true);
  });

  it.runIf(hangs)('hangs a fringe too wide to come round on one screen', () => {
    expect(readPart('fringe', name).width).toBeGreaterThanOrEqual(SCREEN);
  });

  it('brings long runs whose tops have no hole along the line a hero walks', () => {
    const turf = readPart('top', name);

    expect([turf.width % TILE, turf.height]).toEqual([0, 6 * TILE]);
    expect(turf.width).toBeGreaterThanOrEqual(SCREEN);
    Object.values(TOP_ROWS).forEach((row) => {
      expect(isOpaque(turf, { y: row * TILE, width: turf.width, height: 1 })).toBe(true);
    });
  });
});
