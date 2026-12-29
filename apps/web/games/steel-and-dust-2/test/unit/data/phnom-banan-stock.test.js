import { existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { PHNOM_BANAN } from '../../../src/data/backdrops/phnom-banan.js';
import { PHNOM_BANAN as ROAD } from '../../../src/data/missions/specs/26-phnom-banan.js';

const folder = fileURLToPath(new URL('../../../assets/backdrops/phnom-banan/', import.meta.url));
const drawn = Object.entries(PHNOM_BANAN.dress);

function wordsOf(value, words = new Set()) {
  if (typeof value === 'string') {
    words.add(value);
  } else if (value && typeof value === 'object') {
    Object.entries(value).forEach(([key, inner]) => wordsOf(inner, words.add(key)));
  }

  return words;
}

describe("Phnom Banan's stock of dressing", () => {
  it('has every picture it names', () => {
    const pictures = drawn.flatMap(([name, { file, frames = [] }]) => [
      file ?? frames[0] ?? `dress/${name}`,
      ...frames,
    ]);

    expect(pictures.filter((path) => !existsSync(`${folder}${path}.png`))).toEqual([]);
  });

  // each one is a file of its own to load, and nine hundred once lay here that no zone showed
  it('holds little that no zone shows', () => {
    const { dress, ...scene } = PHNOM_BANAN;
    const asked = wordsOf([ROAD, scene]);
    const shown = ([name, { frames = [] }]) =>
      asked.has(name) || frames.some((path) => asked.has(path)) || name.startsWith('dp-tub-');
    const idle = Object.entries(dress).filter((piece) => !shown(piece));

    expect(idle.map(([name]) => name)).toEqual([]);
  });
});
