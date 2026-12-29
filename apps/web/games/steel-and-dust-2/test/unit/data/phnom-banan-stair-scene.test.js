import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { LEAPING_MACAQUE } from '../../../src/data/backdrops/phnom-banan-air-stair-monkeys.js';
import { PHNOM_BANAN_DECKS } from '../../../src/data/backdrops/phnom-banan-decks.js';
import { PHNOM_BANAN_STAIR_SCENE_DRESS } from '../../../src/data/backdrops/phnom-banan-dress-stair-scene.js';
import { readPngAlpha } from '../../support/png-alpha.js';
import { isEmerald, isPlum, paintedHues } from '../../support/png-hues.js';

const folder = fileURLToPath(new URL('../../../assets/backdrops/phnom-banan/', import.meta.url));
const read = (path) => readPngAlpha(`${folder}${path}.png`);
const pieces = Object.entries(PHNOM_BANAN_STAIR_SCENE_DRESS).map(([name, piece]) => [
  name,
  (piece.frames ?? [`dress/${name}`]).map(read),
]);
const decks = Object.keys(PHNOM_BANAN_DECKS)
  .filter((name) => name.startsWith('st'))
  .map((name) => [name, [read(`decks/${name}`)]]);

const isPainted = (image, y) =>
  Array.from({ length: image.width }, (_, x) => image.alpha(x, y)).some((alpha) => alpha > 0);

describe("the Naga Stair's own dressing", () => {
  it.each([...pieces, ...decks])('%s keeps to few colours, none plum or emerald', (_, images) => {
    for (const image of images) {
      const colours = paintedHues(image);

      expect(colours.length).toBeGreaterThan(0);
      expect(colours.length).toBeLessThanOrEqual(24);
      expect(colours.filter((colour) => isPlum(colour) || isEmerald(colour))).toEqual([]);
    }
  });

  it.each(pieces)('%s stands on its last row, all its frames of one size', (_, images) => {
    const [{ width, height }] = images;
    for (const image of images) {
      expect([image.width, image.height]).toEqual([width, height]);
      expect(isPainted(image, height - 1)).toBe(true);
    }
  });
});

describe('the macaque that leaps to the pavilion and back', () => {
  const { loops, movers } = LEAPING_MACAQUE;
  const ticks = ({ frames, period }) => frames.length * period;

  it('is seen in one place at a time', () => {
    const [rail, roof] = loops.map(({ frames }) => frames);

    expect(rail).toHaveLength(roof.length);
    rail.forEach((frame, i) => {
      expect([frame, roof[i]]).toContain('air-off');
    });
  });

  it('is in the air just while it sits on neither', () => {
    const [rail, roof] = loops.map(({ frames }) => frames);
    const away = rail.filter((frame, i) => frame === 'air-off' && roof[i] === 'air-off').length;
    const flown = movers.reduce((sum, { path }) => sum + path.ticks, 0);

    expect(away * loops[0].period).toBe(flown);
    expect(movers.every(({ path }) => path.every === ticks(loops[0]))).toBe(true);
  });

  it('comes down where it is seen sitting next', () => {
    const [rail, roof] = loops.map(({ x }) => x);

    expect(movers.map(({ path }) => [path.from[0], path.to[0]])).toEqual([
      [rail, roof],
      [roof, rail],
    ]);
  });
});
