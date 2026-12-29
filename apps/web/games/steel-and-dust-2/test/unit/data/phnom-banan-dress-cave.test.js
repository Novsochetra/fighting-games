import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { PHNOM_BANAN_DECKS } from '../../../src/data/backdrops/phnom-banan-decks.js';
import { PHNOM_BANAN_CAVE_DRESS } from '../../../src/data/backdrops/phnom-banan-dress-cave.js';
import { PHNOM_BANAN_DEEP_DRESS } from '../../../src/data/backdrops/phnom-banan-dress-deep.js';
import { PHNOM_BANAN_TOWERS_DRESS } from '../../../src/data/backdrops/phnom-banan-dress-towers.js';
import { COVERS } from '../../../src/data/missions/specs/26-phnom-banan-tells.js';
import { readPngAlpha } from '../../support/png-alpha.js';
import { isEmerald, isPlum, paintedHues } from '../../support/png-hues.js';

const folder = fileURLToPath(new URL('../../../assets/backdrops/phnom-banan/', import.meta.url));
const pieces = Object.entries({
  ...PHNOM_BANAN_CAVE_DRESS,
  ...PHNOM_BANAN_DEEP_DRESS,
  ...PHNOM_BANAN_TOWERS_DRESS,
});
const covers = ['crates', 'stalagmites', 'tubSledge', 'towerCornice', 'towerLaterite'];
const myDecks = Object.entries(PHNOM_BANAN_DECKS).filter(([name]) =>
  /^(zs|pb(Stub|Deep(Walk|Camp|Hung)))/.test(name),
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

describe("the dressing of Phnom Banan's caves and towers", () => {
  it('keeps to sixteen colours, none of them plum or emerald', () => {
    for (const [name, piece] of pieces) {
      for (const image of framesOf(name, piece)) {
        expectCleanColours(image, name);
      }
    }
  });

  it('gives the frames of a piece one size, and something to show in each', () => {
    for (const [name, piece] of pieces) {
      const images = framesOf(name, piece);

      for (const image of images) {
        expect([image.width, image.height], name).toEqual([images[0].width, images[0].height]);
        expect(paintedHues(image).length, name).toBeGreaterThan(0);
      }
    }
  });

  it('keeps every flame spot inside its picture', () => {
    for (const [name, piece] of pieces) {
      const [image] = framesOf(name, piece);

      expect(
        (piece.lit ?? []).filter((spot) => !holds(image, spot)),
        name,
      ).toEqual([]);
    }
  });

  it('fills the box of each of its five covers, its foot on the last row', () => {
    for (const cover of covers) {
      const [name, { width, height }] = COVERS[cover];
      const image = read(`dress/${name}`);

      expect(image.width, name).toBeGreaterThanOrEqual(width);
      expect(image.height - 1, name).toBeGreaterThanOrEqual(height);
      expect(row(image, image.height - 1).some(Boolean), name).toBe(true);
    }
  });

  it('gives every deck a surface to walk and something that reaches its last row', () => {
    expect(myDecks).toHaveLength(8);
    for (const [name, { file, walk }] of myDecks) {
      const image = read(file);

      expect(row(image, walk).some(Boolean), name).toBe(true);
      expect(row(image, image.height - 1).some(Boolean), name).toBe(true);
    }
  });

  // the other decks are cut from their zone's tiles and wear all of its colours
  it('keeps the decks painted by themselves to sixteen colours', () => {
    for (const name of ['pbStubTower32', 'pbStubBroken32']) {
      expectCleanColours(read(PHNOM_BANAN_DECKS[name].file), name);
    }
  });
});
