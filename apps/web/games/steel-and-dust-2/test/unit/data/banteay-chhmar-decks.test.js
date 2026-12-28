import { readdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { BANTEAY_CHHMAR_DECKS } from '../../../src/data/backdrops/banteay-chhmar-decks.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const folder = fileURLToPath(new URL('../../../assets/backdrops/banteay-chhmar/', import.meta.url));
const decks = Object.entries(BANTEAY_CHHMAR_DECKS).map(([name, deck]) => ({
  name,
  walk: deck.walk,
  named: Number(name.match(/\d+$/)[0]),
  image: readPngAlpha(`${folder}${deck.file}.png`),
}));

const filled = (image, y) =>
  Array.from({ length: image.width }, (_, x) => image.alpha(x, y)).filter(Boolean).length;

describe("Banteay Chhmar's decks", () => {
  it('are each as wide as their name says, or wider by an eave or a prow', () => {
    for (const { name, named, image } of decks) {
      expect(image.width, name).toBeGreaterThanOrEqual(named);
      expect(image.width, name).toBeLessThanOrEqual(named + 56);
    }
  });

  it('have a surface to walk under the whole of their span', () => {
    for (const { name, named, walk, image } of decks) {
      expect(filled(image, walk + 1), name).toBeGreaterThanOrEqual(named * 0.7);
    }
  });

  it('stand on their last row', () => {
    for (const { name, image } of decks) {
      expect(filled(image, image.height - 1), name).toBeGreaterThan(0);
    }
  });

  it('are the pictures in their folder, each of them stood on somewhere', () => {
    const files = readdirSync(`${folder}decks`).map((file) => file.replace('.png', ''));
    const { terrain } = MISSIONS.find(({ theme }) => theme === 'banteayChhmar');
    const used = new Set(terrain.platforms.map(({ kind }) => kind));
    const names = decks.map(({ name }) => name).sort();

    expect(files.sort()).toEqual(names);
    expect(names.filter((name) => !used.has(name))).toEqual([]);
  });
});
