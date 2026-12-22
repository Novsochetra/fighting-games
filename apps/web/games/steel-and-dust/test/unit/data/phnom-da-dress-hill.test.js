import { existsSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import {
  PHNOM_DA_HILL_DECKS,
  PHNOM_DA_HILL_DRESS,
} from '../../../src/data/backdrops/phnom-da-dress-hill.js';
import { PHNOM_DA_WATER_DRESS } from '../../../src/data/backdrops/phnom-da-dress-water.js';
import { pngSize } from '../../support/png-size.js';

const ART = fileURLToPath(new URL('../../../assets/backdrops/phnom-da/', import.meta.url));
const pathOf = (file) => join(ART, `${file}.png`);
const sizeOf = (file) => pngSize(pathOf(file));

const pieces = Object.entries(PHNOM_DA_HILL_DRESS);
const decks = Object.entries(PHNOM_DA_HILL_DECKS);
const filesOf = ([name, piece]) => [piece.file ?? `dress/${name}`, ...(piece.frames ?? [])];

describe('the dressing of the cut, the cave, the terraces and the court', () => {
  it('finds every picture it names on disk', () => {
    for (const piece of pieces) {
      for (const file of filesOf(piece)) {
        expect(existsSync(pathOf(file)), file).toBe(true);
      }
    }
  });

  it('shares no name with the dressing of the fields and the village', () => {
    const shared = Object.keys(PHNOM_DA_HILL_DRESS).filter((name) => PHNOM_DA_WATER_DRESS[name]);

    expect(shared).toEqual([]);
  });

  it('plays frames of one size, so nothing jumps', () => {
    for (const [name, piece] of pieces.filter(([, each]) => each.frames)) {
      const [first, ...rest] = piece.frames.map(sizeOf);
      for (const size of rest) {
        expect(size, name).toEqual(first);
      }
    }
  });

  it('sets every flame inside its own picture', () => {
    for (const [name, piece] of pieces.filter(([, each]) => each.lit)) {
      const { width, height } = sizeOf(piece.file);
      for (const [x, y] of piece.lit) {
        expect(x >= 0 && x < width && y >= 0 && y < height, `${name} ${x},${y}`).toBe(true);
      }
    }
  });
});

describe('the picture decks of the hill', () => {
  it('walks on a row of its own picture', () => {
    for (const [name, { file, walk }] of decks) {
      expect(sizeOf(file).height, name).toBeGreaterThan(walk);
    }
  });

  it('draws a deck at least as wide as what is walked on, less a pixel of moss', () => {
    for (const [name, { file }] of decks) {
      const walked = Number(/\d+/.exec(name)[0]);
      expect(sizeOf(file).width, name).toBeGreaterThanOrEqual(walked - 1);
    }
  });
});
