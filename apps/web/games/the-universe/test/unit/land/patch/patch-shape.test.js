import { describe, expect, it } from 'vitest';
import { patchKey, POINTS, SHEET, SLOTS } from '../../../../src/land/patch/patch-shape.js';

const LEVELS = [0, 1, 2, 3, 8];

function patchesOf(level) {
  const count = 2 ** level;
  const size = 2 / count;
  const spots = [0, Math.floor(count / 2), count - 1];

  return spots.flatMap((column) =>
    spots.flatMap((row) =>
      [0, 5].map((face) => [column * size - 1, row * size - 1, size, face].join()),
    ),
  );
}

describe('the key of a patch', () => {
  it('is its own for every place, size, side and land', () => {
    const patches = [...new Set(LEVELS.flatMap(patchesOf))].map((text) =>
      text.split(',').map(Number),
    );
    const keys = [1, 2, 900].flatMap((land) => patches.map((patch) => patchKey(land, patch)));
    expect(new Set(keys).size).toBe(keys.length);
    expect(keys.every(Number.isSafeInteger)).toBe(true);
  });
});

describe('the sheet the patches are kept on', () => {
  it('has room for every slot on the smallest phone', () => {
    expect(SHEET ** 2).toBe(SLOTS * POINTS ** 2);
    expect(SHEET).toBeLessThanOrEqual(2048);
  });
});
