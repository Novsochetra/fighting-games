import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { BARAY_PIECES } from '../../../src/data/backdrops/banteay-chhmar-dress-baray.js';
import { CAUSEWAY_PIECES } from '../../../src/data/backdrops/banteay-chhmar-dress-causeway.js';
import { MOAT_PIECES } from '../../../src/data/backdrops/banteay-chhmar-dress-moat.js';
import { BANTEAY_CHHMAR_SPRITES } from '../../../src/data/banteay-chhmar-sprites.js';
import { LAKE_PROP_SETS } from '../../../src/data/lake-prop-sets.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { COVERS } from '../../../src/data/missions/specs/27-banteay-chhmar-tells.js';
import {
  holds,
  hueOf,
  isEmerald,
  isPlum,
  paintedColours,
  picturesIn,
  row,
} from '../../support/piece-pictures.js';
import { pngSize } from '../../support/png-size.js';

const assets = fileURLToPath(new URL('../../../assets/', import.meta.url));
const pieces = [BARAY_PIECES, CAUSEWAY_PIECES, MOAT_PIECES].flatMap((zone) => Object.entries(zone));
const framesOf = picturesIn('banteay-chhmar');

// it flies, so nothing of it need reach its last row
const ALOFT = 'myna-flight';

describe('the dressing of the Dry Baray, the Causeway and the Moat', () => {
  it('has 37 pieces, each name in one zone only', () => {
    expect(pieces).toHaveLength(37);
    expect(new Set(pieces.map(([name]) => name)).size).toBe(pieces.length);
  });

  it('keeps to forty colours, none of them plum or emerald', () => {
    for (const [name, piece] of pieces) {
      for (const image of framesOf(name, piece)) {
        const colours = paintedColours(image);

        expect(colours.length, name).toBeLessThanOrEqual(40);
        expect(
          colours.map(hueOf).filter((one) => isPlum(one) || isEmerald(one)),
          name,
        ).toEqual([]);
      }
    }
  });

  it('stands what stands on its last row, the frames of a piece all one size', () => {
    for (const [name, piece] of pieces) {
      const images = framesOf(name, piece);
      const sizes = images.map((image) => `${image.width}x${image.height}`);

      expect(new Set(sizes).size, name).toBe(1);
      expect(
        name === ALOFT || images.some((image) => row(image, image.height - 1).some(Boolean)),
        name,
      ).toBe(true);
    }
  });

  it('keeps each flame inside its picture', () => {
    for (const [name, piece] of pieces) {
      const [image] = framesOf(name, piece);

      expect(
        (piece.lit ?? []).filter((spot) => !holds(image, spot)),
        name,
      ).toEqual([]);
    }
  });

  it('fills the box of each of its three covers', () => {
    const drawn = Object.fromEntries(pieces);
    const covers = Object.values(COVERS).filter(([name]) => drawn[name]);

    expect(covers).toHaveLength(3);
    for (const [name, { width, height }] of covers) {
      const [image] = framesOf(name, drawn[name]);

      expect(image.width, name).toBeGreaterThanOrEqual(width);
      expect(image.height, name).toBeGreaterThanOrEqual(height);
    }
  });
});

describe("Banteay Chhmar's sheets of jars, fence and boards", () => {
  it('are its own, each as wide as its frames say', () => {
    const { breakables, fence, planks, looks } = LAKE_PROP_SETS.banteayChhmar;

    expect([breakables, fence, planks, ...Object.values(looks)]).toEqual(
      Object.keys(BANTEAY_CHHMAR_SPRITES),
    );
    for (const name of Object.keys(BANTEAY_CHHMAR_SPRITES)) {
      const { file, frameWidth, frameHeight, frames } = LAKE_SPRITES[name];

      expect(pngSize(`${assets}sprites/lake/${file}`), name).toEqual({
        width: frameWidth * frames,
        height: frameHeight,
      });
    }
  });
});
