import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { PHNOM_BANAN_DRESS } from '../../../src/data/backdrops/phnom-banan-dress.js';
import {
  PHNOM_BANAN_SHRINE_DECKS,
  PHNOM_BANAN_SHRINE_SETS,
} from '../../../src/data/backdrops/phnom-banan-shrine-sets.js';
import { SHRINE_DRESS } from '../../../src/data/missions/specs/26-phnom-banan-shrine-dress.js';
import { SHRINE_CAVE } from '../../../src/data/missions/specs/26-phnom-banan-shrine.js';
import { readPngAlpha } from '../../support/png-alpha.js';
import { isEmerald, isPlum, paintedHues } from '../../support/png-hues.js';

const folder = fileURLToPath(new URL('../../../assets/backdrops/phnom-banan/', import.meta.url));
const read = (path) => readPngAlpha(`${folder}${path}.png`);
const framesOf = ([name, { frames }]) => (frames ?? [`dress/${name}`]).map(read);
const sets = Object.entries(PHNOM_BANAN_SHRINE_SETS);
const isClean = (colour) => !isPlum(colour) && !isEmerald(colour);

const ROAD_ROW = 184;
const TERRACES = { from: 224, foot: 42 };
// the shrine's own stretch of the road
const SHRINE = [600, 784];

const filledAcross = (image, row) =>
  Array.from({ length: image.width }, (_, x) => image.alpha(x, row)).filter(Boolean).length;

describe("the Shrine Cave's own large pictures", () => {
  it('are free of plum and emerald, each frame as large as the last', () => {
    for (const piece of sets) {
      const images = framesOf(piece);
      const sizes = images.map(({ width, height }) => `${width}x${height}`);

      expect(new Set(sizes).size, piece[0]).toBe(1);
      expect(images.flatMap(paintedHues).every(isClean), piece[0]).toBe(true);
    }
  });

  it('are all known to the road that places them', () => {
    expect(SHRINE_DRESS.filter(([, name]) => !PHNOM_BANAN_DRESS[name])).toEqual([]);
  });

  it('give each way over the road a whole floor, as wide as the road counts it', () => {
    for (const { kind, width } of SHRINE_CAVE.platforms) {
      const { file, walk } = PHNOM_BANAN_SHRINE_DECKS[kind];

      expect(filledAcross(read(file), walk + 1), kind).toBeGreaterThanOrEqual(width - 4);
    }
  });
});

describe('the rimstone terraces', () => {
  const image = read('dress/zs-terraces');
  const top = ROAD_ROW + TERRACES.foot - image.height;
  const basins = SHRINE_CAVE.flood.basins.slice(0, 5);

  it('are painted under every basin the game fills, from just below its floor', () => {
    for (const [from, to, level] of basins) {
      const floor = ROAD_ROW - (level - 4) - top;
      const columns = Array.from({ length: to - from }, (_, i) => from + i - TERRACES.from);
      const open = columns.filter((x) => !image.alpha(x, floor + 5));

      expect(open.length, `${from}`).toBeLessThanOrEqual(2);
    }
  });

  it('pour only the broad sheets the cave draws itself', () => {
    expect(basins.every(([, , , look]) => look.falls === false)).toBe(true);
  });
});

describe('the drip shrine', () => {
  it('has nothing standing, hung or breakable before it', () => {
    const [from, to] = SHRINE;
    const before = (offset) => offset > from && offset < to;
    const placed = [
      // what hangs under its floor, or lies at the foot of its wall in the water, is out of its sight
      ...SHRINE_DRESS.filter(([, name]) => !/^(zs-root|wf-)/.test(name)),
      ...SHRINE_CAVE.breakables,
      ...SHRINE_CAVE.covers.map(({ at }) => [at]),
      ...SHRINE_CAVE.fallingBlocks.map(({ at }) => [at]),
      ...SHRINE_CAVE.waves.map(({ at }) => [at]),
    ];

    expect(placed.filter(([offset]) => before(offset))).toEqual([]);
  });
});
