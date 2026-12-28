import { describe, expect, it } from 'vitest';
import { GALLERY_PIECES } from '../../../src/data/backdrops/banteay-chhmar-dress-gallery.js';
import { HEART_PIECES } from '../../../src/data/backdrops/banteay-chhmar-dress-heart.js';
import { SANCTUARY_PIECES } from '../../../src/data/backdrops/banteay-chhmar-dress-sanctuary.js';
import { YARD_PIECES } from '../../../src/data/backdrops/banteay-chhmar-dress-yard.js';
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

const zones = [GALLERY_PIECES, YARD_PIECES, HEART_PIECES, SANCTUARY_PIECES];
const pieces = zones.flatMap((zone) => Object.entries(zone));
const framesOf = picturesIn('banteay-chhmar');

const HUNG = /^(he-curtain|yd-swing)/;

describe("the dressing of Banteay Chhmar's eclipse zones", () => {
  it('has 62 pieces, each name in one zone only', () => {
    expect(pieces).toHaveLength(62);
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

  it('stands every frame on its last row, the frames of a piece all one size', () => {
    for (const [name, piece] of pieces) {
      const images = framesOf(name, piece);

      for (const image of images) {
        expect([image.width, image.height], name).toEqual([images[0].width, images[0].height]);
        expect(HUNG.test(name) || row(image, image.height - 1).some(Boolean), name).toBe(true);
      }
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

  it('fills the box of each of its two covers', () => {
    const drawn = Object.fromEntries(pieces);
    const covers = Object.values(COVERS).filter(([name]) => drawn[name]);

    expect(covers).toHaveLength(2);
    for (const [name, { width, height }] of covers) {
      const [image] = framesOf(name, drawn[name]);

      expect(image.width, name).toBeGreaterThanOrEqual(width);
      expect(image.height, name).toBeGreaterThanOrEqual(height);
    }
  });
});
