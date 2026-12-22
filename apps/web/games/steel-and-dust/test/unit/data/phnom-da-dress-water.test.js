import { existsSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import {
  PHNOM_DA_WATER_DECKS,
  PHNOM_DA_WATER_DRESS,
} from '../../../src/data/backdrops/phnom-da-dress-water.js';
import { pngSize } from '../../support/png-size.js';

const ART = fileURLToPath(new URL('../../../assets/backdrops/phnom-da/', import.meta.url));
const pathOf = (file) => join(ART, `${file}.png`);
const sizeOf = (file) => pngSize(pathOf(file));

const pieces = Object.entries(PHNOM_DA_WATER_DRESS);
const filesOf = (name, piece) =>
  [piece.file ?? `dress/${name}`, piece.awake, ...(piece.frames ?? [])].filter(Boolean);

describe('the dressing of the fields, the canal and the village', () => {
  it('finds every picture it names on disk', () => {
    for (const [name, piece] of pieces) {
      for (const file of filesOf(name, piece)) {
        expect(existsSync(pathOf(file)), `${name}: ${file}`).toBe(true);
      }
    }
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

  it('gives a bird that takes off its rests and its two wing beats', () => {
    const birds = pieces.filter(([, piece]) => piece.bolts && piece.frames);
    expect(birds.map(([name]) => name)).toEqual(['kingfisher-shy']);
    for (const [name, { frames, bolts }] of birds) {
      expect(frames.length, name).toBeGreaterThanOrEqual(bolts.rests + bolts.wings);
    }
  });
});

describe('the decks of the fields and the village', () => {
  it('walks on a row of its own picture', () => {
    for (const [name, { file, walk }] of Object.entries(PHNOM_DA_WATER_DECKS)) {
      expect(sizeOf(file).height, name).toBeGreaterThan(walk);
    }
  });

  it('draws a walkway and a stage as wide as the deck they stand for', () => {
    for (const [name, { file }] of Object.entries(PHNOM_DA_WATER_DECKS)) {
      const width = /^pd(?:Walk|Stage)(\d+)/.exec(name)?.[1];
      if (width) {
        expect(sizeOf(file).width, name).toBe(Number(width));
      }
    }
  });
});
