import { existsSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { PAINTED_BACKDROPS } from '../../../src/data/backdrops/index.js';
import { readPngAlpha } from '../../support/png-alpha.js';
import { stripKitProblems } from '../../support/strip-kit-pictures.js';

const BACKDROPS = join(import.meta.dirname, '../../../assets/backdrops');

const STRIP_KITS = Object.values(PAINTED_BACKDROPS).flatMap(({ folder, tileKits }) =>
  (tileKits ?? []).filter((kit) => kit.strip).map((kit) => ({ kit, folder })),
);

// two kits of Beng Mealea and one of Neak Pean were painted before this check and stay as they are: the bank
// hangs over no low gap, the one place its clear row would show, the rubble's courses meet in a joint of its
// stones, and the causeway's two seams are a painter's to close, never a script's. Neak Pean's drain is one
// painting over its tiles, whose own cells show nothing (neak-pean-kits.test.js). Banteay Chhmar's courses
// meet in the joints of stones, and one stone of its heart is worn round deeper than the check lets pass.
// Phnom Banan's bank turns wet and green at the river and its Deep's rock dark at its foot, each once, in a fill
// taller than the view, so where it wraps is never on the screen. The Tonle Sap's bank is packed earth and
// stones whose rows wrap in a joint of them
const KNOWN = {
  'bm-bank': ['fringe: a clear last row'],
  'bm-rubble': ['fill: a seam where it wraps down'],
  'np-causeway': ['fill: a seam where it wraps down', 'fringe: a seam where it wraps'],
  'np-drain': ['kit: a hole in its cells of fill', 'fill: a hole'],
  'bc-bed': ['fill: a seam where it wraps down'],
  'bc-cause': ['fill: a seam where it wraps down', 'mat: a seam where it wraps'],
  'bc-heart': ['kit: a hole in the walk line'],
  'pb-bank': ['fill: a seam where it wraps down'],
  'pb-deep': ['fill: a seam where it wraps down'],
  'ts-bank': ['fill: a seam where it wraps down'],
};

function picturesOf({ folder, kit }) {
  const parts = ['kit', 'fill', kit.fringe && 'fringe', kit.mat && 'mat'].filter(Boolean);
  const read = (part) => {
    const path = join(BACKDROPS, folder, `${part}-${kit.name}.png`);

    return existsSync(path) ? readPngAlpha(path) : null;
  };

  return Object.fromEntries(parts.map((part) => [part, read(part)]));
}

describe('the pictures of the strip kits', () => {
  it('are as the strip drawer reads them', () => {
    for (const entry of STRIP_KITS) {
      const { name } = entry.kit;

      expect(stripKitProblems(picturesOf(entry)), name).toEqual(KNOWN[name] ?? []);
    }
  });
});

const GREY = [120, 120, 120];
const picture = (width, height, { alpha = () => 255, rgb = () => GREY } = {}) => ({
  width,
  height,
  alpha,
  rgb,
});
const whole = (more) => ({
  kit: picture(128, 176),
  fill: picture(384, 96),
  fringe: picture(64, 24),
  mat: picture(256, 96),
  ...more,
});

describe('what is wrong with a strip kit', () => {
  it('is nothing where all its pictures are whole, on the grid and run round', () => {
    expect(stripKitProblems(whole())).toEqual([]);
  });

  it('is a picture missing or of the wrong size', () => {
    const sizes = { kit: picture(128, 128), fill: picture(200, 96), fringe: null };

    expect(stripKitProblems(whole({ ...sizes, mat: picture(240, 96) }))).toEqual([
      'kit: not 128 by 176',
      'fill: off the grid',
      'fill: under 384 by 96',
      'fringe: missing',
      'mat: not 96 tall on the grid, 256 wide or more',
    ]);
  });

  it('is a hole in what is walked on or walled, and a fringe that ends short', () => {
    const holed = (width, height, [holeX, holeY]) =>
      picture(width, height, { alpha: (x, y) => (x === holeX && y === holeY ? 0 : 255) });
    const short = picture(64, 24, { alpha: (_x, y) => (y < 23 ? 255 : 0) });

    expect(
      stripKitProblems(
        whole({
          kit: holed(128, 176, [20, 16]),
          fill: holed(384, 96, [5, 5]),
          fringe: short,
          mat: holed(256, 96, [255, 16]),
        }),
      ),
    ).toEqual([
      'kit: a hole in the walk line',
      'fill: a hole',
      'fringe: a clear last row',
      'mat: a hole in the walk line',
    ]);
  });

  it('is a seam where it wraps, and magenta left from its painting', () => {
    const slope = picture(384, 96, { rgb: (x) => [x / 2, x / 2, x / 2] });
    const pink = picture(64, 24, { rgb: (x, y) => (x + y ? GREY : [230, 20, 200]) });

    expect(stripKitProblems(whole({ fill: slope, fringe: pink }))).toContain(
      'fill: a seam where it wraps across',
    );
    expect(stripKitProblems(whole({ fringe: pink }))).toContain('fringe: magenta left in it');
  });
});
