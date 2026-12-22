import { existsSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { PHNOM_DA_TERRACES_DRESS } from '../../../src/data/backdrops/phnom-da-dress-terraces.js';
import { BRICK_TERRACES } from '../../../src/data/missions/specs/21-phnom-da-terraces.js';
import { pngSize } from '../../support/png-size.js';

const ART = fileURLToPath(new URL('../../../assets/backdrops/phnom-da/', import.meta.url));
const pathOf = (file) => join(ART, `${file}.png`);

const pieces = Object.entries(PHNOM_DA_TERRACES_DRESS);
const placed = new Set(BRICK_TERRACES.dress.map(([, name]) => name));

describe('the dressing of the brick terraces', () => {
  it('finds every picture it names on disk', () => {
    for (const [name, piece] of pieces) {
      for (const file of [piece.file, ...(piece.frames ?? [])]) {
        expect(existsSync(pathOf(file)), `${name}: ${file}`).toBe(true);
      }
    }
  });

  it('plays frames of one size, so nothing jumps', () => {
    for (const [name, { frames }] of pieces.filter(([, piece]) => piece.frames)) {
      const [first, ...rest] = frames.map((file) => pngSize(pathOf(file)));
      for (const size of rest) {
        expect(size, name).toEqual(first);
      }
    }
  });

  it('keeps no piece that stands nowhere', () => {
    const covers = BRICK_TERRACES.covers.map(([, name]) => name);
    const tells = BRICK_TERRACES.waves.flatMap(({ tell }) =>
      tell ? [tell.sprite, tell.flush] : [],
    );
    const unused = pieces.map(([name]) => name).filter((name) => !placed.has(name));

    expect(unused.filter((name) => ![...covers, ...tells].includes(name))).toEqual([]);
  });

  it('gives the wagtail its bobbing rests and two wing beats, and nothing between them', () => {
    const { frames, bolts } = PHNOM_DA_TERRACES_DRESS['terrace-wagtail'];

    expect(frames).toHaveLength(bolts.rests + bolts.wings);
    expect(new Set(frames.slice(0, bolts.rests)).size).toBe(3);
    expect(placed.has('terrace-wagtail')).toBe(true);
  });
});
