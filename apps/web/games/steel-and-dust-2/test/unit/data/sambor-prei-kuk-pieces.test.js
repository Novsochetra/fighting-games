import { existsSync, readdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { SAMBOR_PREI_KUK } from '../../../src/data/backdrops/sambor-prei-kuk.js';
import { SAMBOR_PREI_KUK_DECKS } from '../../../src/data/backdrops/sambor-prei-kuk-decks.js';
import { SAMBOR_PREI_KUK_DRESS } from '../../../src/data/backdrops/sambor-prei-kuk-dress.js';
import * as lamps from '../../../src/data/backdrops/sambor-prei-kuk-lamps.js';
import { BREAKABLE_KINDS } from '../../../src/data/lake-hazards.js';
import { LAKE_PROP_SETS } from '../../../src/data/lake-prop-sets.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { COVERS } from '../../../src/data/missions/specs/22-sambor-prei-kuk-tells.js';
import { SAMBOR_PREI_KUK as ROAD } from '../../../src/data/missions/specs/22-sambor-prei-kuk.js';
import { loadPaintedBackdrop } from '../../../src/render/scene/painted-backdrop.js';
import { pngSize } from '../../support/png-size.js';

const pictureAt = (path) => fileURLToPath(new URL(`../../../assets/${path}`, import.meta.url));
const inFolder = (file) => pictureAt(`backdrops/sambor-prei-kuk/${file}.png`);

const picturesOf = (name, piece) => [piece.file ?? `dress/${name}`, ...(piece.frames ?? [])];

const dress = Object.entries(SAMBOR_PREI_KUK_DRESS);

describe("Sambor Prei Kuk's pieces", () => {
  it('are all drawn, every frame of them', () => {
    const missing = dress
      .flatMap(([name, piece]) => picturesOf(name, piece))
      .filter((file) => !existsSync(inFolder(file)));

    expect(missing).toEqual([]);
  });

  it('are every picture in the folder: none lies there that nothing loads', () => {
    const asked = new Set();
    const createImage = () => ({
      set src(address) {
        asked.add(address.split('/sambor-prei-kuk/')[1]);
      },
    });
    loadPaintedBackdrop({ createImage, baseUrl: '' }, SAMBOR_PREI_KUK);

    const files = readdirSync(pictureAt('backdrops/sambor-prei-kuk'), { recursive: true });
    const pictures = files.filter((file) => file.endsWith('.png'));

    expect(pictures.filter((file) => !asked.has(file))).toEqual([]);
  });

  it('keep one size through their frames, so nothing jumps as it moves', () => {
    for (const [name, { frames = [] }] of dress) {
      const sizes = new Set(frames.map((file) => JSON.stringify(pngSize(inFolder(file)))));

      expect(sizes.size, name).toBeLessThanOrEqual(1);
    }
  });

  it('hang by families whose longest has the plain name', () => {
    const families = ['hang-root', 'hang-fig', 'hang-creep'];
    for (const family of families) {
      const kin = dress.filter(([name]) => name.replace(/-\d+$/, '') === family);
      const longest = pngSize(inFolder(`dress/${family}`)).height;

      expect(kin.length, family).toBeGreaterThanOrEqual(3);
      kin.forEach(([name]) =>
        expect(pngSize(inFolder(`dress/${name}`)).height, name).toBeLessThanOrEqual(longest),
      );
    }
  });

  it('give a raider room to crouch behind each cover', () => {
    for (const [piece, { width, height }] of Object.values(COVERS)) {
      const picture = pngSize(inFolder(`dress/${piece}`));

      expect(width, piece).toBeGreaterThanOrEqual(30);
      expect(height, piece).toBeGreaterThanOrEqual(36);
      expect(picture.width, piece).toBeGreaterThanOrEqual(width);
      expect(picture.height, piece).toBeGreaterThan(height);
    }
  });
});

describe("Sambor Prei Kuk's decks", () => {
  it('are drawn, each with its walk row in its picture and as wide as its span', () => {
    for (const [name, { file, walk }] of Object.entries(SAMBOR_PREI_KUK_DECKS)) {
      const span = Number(/\d+$/.exec(name)?.[0] ?? 0);
      const { width, height } = pngSize(inFolder(file));

      expect(walk, name).toBeLessThan(height);
      expect(width, name).toBeGreaterThanOrEqual(span);
    }
  });
});

describe("Sambor Prei Kuk's lamps", () => {
  it('throw only light that is drawn and loaded', () => {
    const { LAMP_FX, ...makers } = lamps;
    const helpers = [lamps.lampsBehind, lamps.lampsOf, lamps.lightAt];
    const laid = Object.values(makers)
      .filter((make) => !helpers.includes(make))
      .flatMap((make) => make(100, 150))
      .map(({ name }) => name);

    expect(laid.filter((name) => !LAMP_FX.includes(name))).toEqual([]);
    expect(LAMP_FX.filter((name) => !existsSync(inFolder(`fx/${name}`)))).toEqual([]);
  });
});

describe("Sambor Prei Kuk's breakables", () => {
  it('have both frames of every kind on their sheet', () => {
    const sheets = Object.values(LAKE_PROP_SETS.sambor).map((name) => LAKE_SPRITES[name]);
    for (const { file, frameWidth, frameHeight, frames } of sheets) {
      expect(pngSize(pictureAt(`sprites/lake/${file}`)), file).toEqual({
        width: frameWidth * frames,
        height: frameHeight,
      });
    }

    const laid = ROAD.zones.flatMap(({ breakables = [] }) => breakables.map(([, kind]) => kind));
    const last = Math.max(...laid.map((kind) => BREAKABLE_KINDS[kind].frame));
    expect(last + 1).toBeLessThan(LAKE_SPRITES.spBreakables.frames);
  });
});
