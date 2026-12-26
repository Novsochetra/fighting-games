import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { NEAK_PEAN_TEMPLE_DECKS } from '../../../src/data/backdrops/neak-pean-decks-temple.js';
import { NEAK_PEAN_CONDUIT_DRESS } from '../../../src/data/backdrops/neak-pean-dress-conduit.js';
import { NEAK_PEAN_POOLS_DRESS } from '../../../src/data/backdrops/neak-pean-dress-pools.js';
import { COVERS } from '../../../src/data/missions/specs/25-neak-pean-tells.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const folder = fileURLToPath(new URL('../../../assets/backdrops/neak-pean/', import.meta.url));
const pieces = Object.entries({
  ...NEAK_PEAN_POOLS_DRESS,
  ...NEAK_PEAN_CONDUIT_DRESS,
});
const framesOf = (name, { file, frames = [] }) =>
  [...new Set([file ?? `dress/${name}`, ...frames])].map((path) =>
    readPngAlpha(`${folder}${path}.png`),
  );

// a painting is cut to forty colours at most, and a piece may be set together from two; a road of
// stones wider than the screen comes from one more for every screen of it
const PAINTED = 48;
const SCREEN = 384;

const row = (image, y) => Array.from({ length: image.width }, (_, x) => image.alpha(x, y));

function paintedColours(image) {
  const colours = new Map();
  for (let y = 0; y < image.height; y++) {
    for (let x = 0; x < image.width; x++) {
      if (image.alpha(x, y) > 0) {
        colours.set(image.colorKey(x, y), image.rgb(x, y));
      }
    }
  }

  return [...colours.values()];
}

function hueOf([red, green, blue]) {
  const most = Math.max(red, green, blue);
  const span = most - Math.min(red, green, blue);
  const offsets = { [blue]: 4 + (red - green) / span, [green]: 2 + (blue - red) / span };
  const sixth = offsets[most] ?? ((green - blue) / span + 6) % 6;

  return { hue: span ? sixth * 60 : 0, saturation: most ? span / most : 0, value: most / 255 };
}

const isPlum = ({ hue, saturation, value }) =>
  hue >= 255 && hue <= 345 && saturation > 0.18 && value > 0.12;
const isEmerald = ({ hue, saturation, value }) =>
  hue >= 130 && hue <= 162 && saturation > 0.6 && value > 0.45;
const holds = ({ width, height }, [x, y]) => x >= 0 && x < width && y >= 0 && y < height;

describe("the dressing of Neak Pean's temple zones", () => {
  it('keeps to the colours of its painting, none of them plum or emerald', () => {
    for (const [name, piece] of pieces) {
      for (const image of framesOf(name, piece)) {
        const colours = paintedColours(image);

        expect(colours.length, name).toBeLessThanOrEqual(PAINTED * Math.ceil(image.width / SCREEN));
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
        expect(row(image, image.height - 1).some(Boolean), name).toBe(true);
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

  it('fills the box of every cover it draws', () => {
    for (const [name, { width, height }] of Object.values(COVERS)) {
      const piece = Object.fromEntries(pieces)[name];

      if (!piece) {
        continue;
      }

      const [image] = framesOf(name, piece);
      expect(image.width, name).toBeGreaterThanOrEqual(width);
      expect(image.height - piece.sink, name).toBeGreaterThanOrEqual(height);
    }
  });

  it('gives every deck a surface to walk and something that reaches its last row', () => {
    for (const [name, { file, walk }] of Object.entries(NEAK_PEAN_TEMPLE_DECKS)) {
      const image = readPngAlpha(`${folder}${file}.png`);

      expect(row(image, walk).some(Boolean), name).toBe(true);
      expect(row(image, image.height - 1).some(Boolean), name).toBe(true);
    }
  });
});
