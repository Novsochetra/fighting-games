import { join } from 'node:path';
import { expect, it } from 'vitest';
import { PHNOM_BANAN_TRESTLES } from '../../../src/data/backdrops/phnom-banan-dress-trestles.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const FOLDER = join(import.meta.dirname, '../../../assets/backdrops/phnom-banan/dress');
// a trestle goes this far behind the posts at each end of its span
const TUCK = 8;
const SCREEN_FOOT = 32;
const DECK = 8;

it.each(Object.entries(PHNOM_BANAN_TRESTLES))(
  '%s fits its span and hangs from its deck down to the foot of the screen',
  (name, { behind, sink }) => {
    const [span, rise] = name.split('-').slice(1).map(Number);
    const { width, height } = readPngAlpha(join(FOLDER, `${name}.png`));

    expect([width, height]).toEqual([span + TUCK * 2, rise + SCREEN_FOOT]);
    expect([behind, sink]).toEqual([true, height]);
  },
);

it.each(Object.keys(PHNOM_BANAN_TRESTLES))(
  '%s never shows over its deck, and is mostly air',
  (name) => {
    const { width, height, alpha } = readPngAlpha(join(FOLDER, `${name}.png`));
    const columns = Array.from({ length: width }, (_, x) => x);
    const paintedIn = (y) => columns.filter((x) => alpha(x, y) > 0).length;
    const painted = Array.from({ length: height }, (_, y) => paintedIn(y));

    expect(painted.slice(0, DECK - 1).every((count) => count === 0)).toBe(true);
    expect(painted.reduce((sum, count) => sum + count, 0) / (width * height)).toBeLessThan(0.45);
  },
);
