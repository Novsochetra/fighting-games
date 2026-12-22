import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { SAMBOR_PREI_KUK } from '../../../src/art/painted-themes/sambor-prei-kuk.js';
import { SAMBOR_PREI_KUK_KITS } from '../../../src/data/backdrops/sambor-prei-kuk-kits.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const FOLDER = join(import.meta.dirname, '../../../assets/backdrops/sambor-prei-kuk');
const read = (part, { name }) => readPngAlpha(join(FOLDER, `${part}-${name}.png`));
const PARTS = ['kit', 'fill', 'fringe', 'top'];
const WALK_ROW = 16;

const lightOf = ([red, green, blue]) => red * 0.3 + green * 0.59 + blue * 0.11;
const isMagenta = ([red, green, blue]) => red - green > 80 && blue - green > 40;

function pixelsOf(picture) {
  return Array.from({ length: picture.width * picture.height }, (_, i) => [
    i % picture.width,
    Math.floor(i / picture.width),
  ]);
}

function meanLightJump(picture, one, other) {
  const rows = Array.from({ length: picture.height }, (_, y) => y).filter(
    (y) => picture.alpha(one, y) === 255 && picture.alpha(other, y) === 255,
  );
  const jumps = rows.map((y) =>
    Math.abs(lightOf(picture.rgb(one, y)) - lightOf(picture.rgb(other, y))),
  );

  return jumps.reduce((sum, jump) => sum + jump, 0) / Math.max(1, jumps.length);
}

// a picture that wraps jumps no more at its seam than at its loudest joint inside
function expectNoSeam(picture, label) {
  const inside = Array.from({ length: picture.width - 1 }, (_, x) =>
    meanLightJump(picture, x, x + 1),
  );

  expect(meanLightJump(picture, picture.width - 1, 0), label).toBeLessThanOrEqual(
    Math.max(...inside),
  );
}

describe.each(SAMBOR_PREI_KUK_KITS)('the ground of $name', (kit) => {
  const pictures = Object.fromEntries(PARTS.map((part) => [part, read(part, kit)]));

  it('has pictures of the sizes the strip drawer reads', () => {
    const { kit: atlas, fill, fringe, top } = pictures;

    expect([atlas.width, atlas.height]).toEqual([128, 176]);
    expect([fill.width % 16, fill.height % 16]).toEqual([0, 0]);
    expect(fill.width).toBeGreaterThanOrEqual(384);
    expect(fill.height).toBeGreaterThanOrEqual(128);
    expect(fringe.width % 16).toBe(0);
    expect(fringe.width).toBeGreaterThanOrEqual(200);
    expect(fringe.height).toBeLessThanOrEqual(40);
    expect([top.width % 16, top.height]).toEqual([0, 96]);
    expect(top.width).toBeGreaterThanOrEqual(256);
  });

  it('runs round with no seam', () => {
    const { fill, fringe, top } = pictures;

    expectNoSeam(fill, 'fill');
    expectNoSeam(fringe, 'fringe');
    expectNoSeam(top, 'top');
  });

  it('fills its wall and its walk line with no hole', () => {
    const { fill, top, kit: atlas } = pictures;
    const holes = pixelsOf(fill).filter(([x, y]) => fill.alpha(x, y) < 255);
    const openIn = (picture, width) =>
      Array.from({ length: width }, (_, x) => x).filter((x) => picture.alpha(x, WALK_ROW) < 255);

    expect(holes).toEqual([]);
    expect(openIn(top, top.width)).toEqual([]);
    expect(openIn(atlas, 96)).toEqual([]);
  });

  // the strip drawer keeps a fringe's last rows over a low gap, so they hold its longest tips
  it('hangs its fringe down to its last row', () => {
    const { fringe } = pictures;
    const foot = Array.from({ length: fringe.width }, (_, x) => fringe.alpha(x, fringe.height - 1));

    expect(foot.some((alpha) => alpha > 0)).toBe(true);
  });

  it('keeps no magenta of its paintings', () => {
    for (const [part, picture] of Object.entries(pictures)) {
      const pink = pixelsOf(picture).filter(
        ([x, y]) => picture.alpha(x, y) > 0 && isMagenta(picture.rgb(x, y)),
      );

      expect(pink, part).toEqual([]);
    }
  });

  it('eases into a shade its theme names', () => {
    expect(SAMBOR_PREI_KUK.ground.kitShades[kit.shade]).toMatch(/^#[0-9a-f]{6}$/);
  });
});
