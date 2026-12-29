import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { PHNOM_BANAN_DECKS } from '../../../src/data/backdrops/phnom-banan-decks.js';
import { PHNOM_BANAN_COVERS } from '../../../src/data/backdrops/phnom-banan-dress-covers.js';
import { PHNOM_BANAN_RIVER_DRESS } from '../../../src/data/backdrops/phnom-banan-dress-river.js';
import { PHNOM_BANAN_STAIR_DRESS } from '../../../src/data/backdrops/phnom-banan-dress-stair.js';
import { COVERS } from '../../../src/data/missions/specs/26-phnom-banan-tells.js';
import { PHNOM_BANAN_SPRITES } from '../../../src/data/phnom-banan-sprites.js';
import { readPngAlpha } from '../../support/png-alpha.js';
import { isEmerald, isPlum, paintedHues } from '../../support/png-hues.js';
import { pngSize } from '../../support/png-size.js';

const assets = fileURLToPath(new URL('../../../assets/', import.meta.url));
const folder = `${assets}backdrops/phnom-banan/`;
const myCovers = ['boat', 'bamboo', 'oxCart', 'fishBaskets', 'juiceCart', 'sackSledge'];
const tells = ['myna', 'myna-flight'];
const pieces = Object.entries({
  ...PHNOM_BANAN_RIVER_DRESS,
  ...PHNOM_BANAN_STAIR_DRESS,
  ...Object.fromEntries(tells.map((name) => [name, PHNOM_BANAN_COVERS[name]])),
});
const myDecks = Object.entries(PHNOM_BANAN_DECKS).filter(([name]) =>
  /^(st|br(Stage|RopeWalk|Raft)|pb(Palm|River|GalleryRoof))/.test(name),
);

const read = (path) => readPngAlpha(`${folder}${path}.png`);
const framesOf = (name, { frames }) => (frames ?? [`dress/${name}`]).map(read);
const row = (image, y) => Array.from({ length: image.width }, (_, x) => image.alpha(x, y));
const holds = ({ width, height }, [x, y]) => x >= 0 && x < width && y >= 0 && y < height;

function expectCleanColours(image, name) {
  const colours = paintedHues(image);

  expect(colours.length, name).toBeLessThanOrEqual(16);
  expect(
    colours.filter((colour) => isPlum(colour) || isEmerald(colour)),
    name,
  ).toEqual([]);
}

describe("the dressing of Phnom Banan's river, bridge, stair and cliff path", () => {
  it('keeps to sixteen colours, none of them plum or emerald', () => {
    for (const [name, piece] of pieces) {
      const images = framesOf(name, piece);

      // a leaping fish is under the water for some of its frames, but never for the first
      expect(paintedHues(images[0]).length, name).toBeGreaterThan(0);
      for (const image of images) {
        expectCleanColours(image, name);
      }
    }
  });

  it('gives the frames of a piece one size', () => {
    for (const [name, piece] of pieces) {
      const sizes = framesOf(name, piece).map(({ width, height }) => `${width}x${height}`);

      expect(new Set(sizes).size, name).toBe(1);
    }
  });

  it('keeps every flame and lamp spot inside its picture', () => {
    for (const [name, piece] of pieces) {
      const [image] = framesOf(name, piece);

      expect(
        (piece.lit ?? []).filter((spot) => !holds(image, spot)),
        name,
      ).toEqual([]);
    }
  });

  it('fills the box of each of its six covers, its foot on the last row', () => {
    for (const cover of myCovers) {
      const [name, { width, height }] = COVERS[cover];
      const image = read(`dress/${name}`);

      expect(image.width, name).toBeGreaterThanOrEqual(width);
      expect(image.height - 1, name).toBeGreaterThanOrEqual(height);
      expect(row(image, image.height - 1).some(Boolean), name).toBe(true);
    }
  });

  it('gives every deck a surface to walk and legs down to its last row', () => {
    expect(myDecks).toHaveLength(9);
    for (const [name, { file, walk }] of myDecks) {
      const image = read(file);

      expect(row(image, walk).some(Boolean), name).toBe(true);
      expect(row(image, image.height - 1).some(Boolean), name).toBe(true);
    }
  });

  // the other decks are cut from their zone's tiles and wear all of its colours
  it('keeps the decks painted by themselves to sixteen colours', () => {
    for (const name of ['pbPalm160', 'pbGalleryRoof80']) {
      expectCleanColours(read(PHNOM_BANAN_DECKS[name].file), name);
    }
  });
});

describe("Phnom Banan's road props", () => {
  it('have every frame their table names', () => {
    for (const sheet of Object.values(PHNOM_BANAN_SPRITES)) {
      const size = pngSize(`${assets}sprites/lake/${sheet.file}`);

      expect(size, sheet.file).toEqual({
        width: sheet.frameWidth * sheet.frames,
        height: sheet.frameHeight,
      });
    }
  });
});
