import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { NEAK_PEAN_BACK_TEXTURES } from '../../../src/data/backdrops/neak-pean-kits.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const FOLDER = join(import.meta.dirname, '../../../assets/backdrops/neak-pean');
const SCREEN = 384;
// a wall from a roof down to the foot of the screen, and the rows of it the screen never shows
const TALLEST = 208;
const VIEW = 216;

const read = (name) => readPngAlpha(join(FOLDER, `${name}.png`));

const isOpaque = ({ width, height, alpha }) =>
  Array.from({ length: width * height }, (_, i) => alpha(i % width, Math.floor(i / width))).every(
    (value) => value === 255,
  );

describe("the painted walls at the back of Neak Pean's hollows", () => {
  it.each(NEAK_PEAN_BACK_TEXTURES)('%s fills a screen with no hole in it', (name) => {
    const wall = read(name);

    expect([wall.width, wall.height]).toEqual([SCREEN, TALLEST]);
    expect(isOpaque(wall)).toBe(true);
  });

  // a wall whose painting the road does not load stays the kit's plain stone, without a word
  it('are the only ones its zones name', () => {
    const named = MISSIONS.find((one) => one.theme === 'neakPean').zones.flatMap(({ tiles }) =>
      (tiles?.backs ?? []).map(({ texture }) => texture).filter(Boolean),
    );

    expect(named.filter((name) => !NEAK_PEAN_BACK_TEXTURES.includes(name))).toEqual([]);
  });
});

// their stone changes with the height on the screen (algae at the water, shade in the roofs), so a
// tile that came round within the view would show a second waterline
it.each(['fill-np-pools', 'fill-np-drain'])('%s is taller than the view', (name) => {
  expect(read(name).height).toBeGreaterThanOrEqual(VIEW);
});
