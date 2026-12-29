import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { VIEW_HEIGHT } from '../../../src/config.js';
import { PB_FALL } from '../../../src/data/backdrops/phnom-banan-fall.js';
import { PB_HOIST } from '../../../src/data/backdrops/phnom-banan-hoist.js';
import { PHNOM_BANAN_DEEP_ROCK } from '../../../src/data/backdrops/phnom-banan-dress-deep-rock.js';
import { DEEP_DRESS } from '../../../src/data/missions/specs/26-phnom-banan-deep-dress.js';
import { DEEP_ROOF } from '../../../src/data/missions/specs/26-phnom-banan-deep-roof.js';
import { THE_DEEP } from '../../../src/data/missions/specs/26-phnom-banan-deep.js';
import { COVERS } from '../../../src/data/missions/specs/26-phnom-banan-tells.js';
import { readPngAlpha } from '../../support/png-alpha.js';
import { isEmerald, isPlum, paintedHues } from '../../support/png-hues.js';

const ROAD_BEFORE = -300;
const ZONE_WIDTH = 1152;
const folder = fileURLToPath(new URL('../../../assets/backdrops/phnom-banan/', import.meta.url));
const read = (path) => readPngAlpha(`${folder}${path}.png`);
const isTeeth = (name) => name.startsWith('dp-teeth-');
const pieces = Object.entries(PHNOM_BANAN_DEEP_ROCK);
const slices = DEEP_DRESS.filter(([, name]) => isTeeth(name)).map(([left, name]) => ({
  left,
  image: read(`dress/${name}`),
}));
const framesOf = (name, { frames }) => (frames ?? [`dress/${name}`]).map(read);

function isPaintedAt(offset, row) {
  const slice = slices.findLast(({ left }) => left <= offset);

  return slice.image.alpha(offset - slice.left, row) > 0;
}

const roofAt = (offset) => DEEP_ROOF.find(([from, to]) => offset >= from && offset < to)?.[3];

function floorAt(offset) {
  return THE_DEEP.ground.findLast(([from]) => from <= offset)[1];
}

describe("the stone teeth of the Deep's roof", () => {
  it('are cut into slices as tall as the view that run on over the whole zone', () => {
    expect(slices[0].left).toBe(ROAD_BEFORE);
    for (const [i, { left, image }] of slices.entries()) {
      expect(image.height).toBe(VIEW_HEIGHT);
      expect(left + image.width).toBe(slices[i + 1]?.left ?? ZONE_WIDTH);
    }
  });

  it('hang from closed roof only, never over an open shaft', () => {
    for (let offset = 24; offset < 72; offset += 1) {
      const rows = Array.from({ length: VIEW_HEIGHT }, (_, row) => isPaintedAt(offset, row));

      expect(roofAt(offset), `${offset}`).toBeUndefined();
      expect(rows.some(Boolean), `${offset}`).toBe(false);
    }
  });
});

describe("what stands and hangs on the Deep's rock", () => {
  it('keeps to sixteen colours, none of them plum or emerald, its frames of one size', () => {
    for (const [name, piece] of pieces) {
      const images = framesOf(name, piece);
      for (const image of images) {
        const colours = paintedHues(image);
        expect(colours.length, name).toBeLessThanOrEqual(16);
        expect(colours.filter((colour) => isPlum(colour) || isEmerald(colour))).toEqual([]);
        expect([image.width, image.height], name).toEqual([images[0].width, images[0].height]);
      }
    }
  });

  it('hangs its sleepers and crystals out of the stone, not out of the air', () => {
    const hanging = DEEP_DRESS.filter(([, name]) => /sleepers|-hang/.test(name));

    expect(hanging.length).toBeGreaterThanOrEqual(6);
    for (const [offset, name, raise] of hanging) {
      const { height } = framesOf(name, PHNOM_BANAN_DEEP_ROCK[name])[0];
      const top = 184 - floorAt(offset) - raise - height;

      expect(top, name).toBeLessThan(184 - roofAt(offset));
    }
  });

  it('fills the box of each of its covers', () => {
    for (const cover of ['deepSacks', 'deepTubs', 'deepCart']) {
      const [name, { width, height }] = COVERS[cover];
      const image = read(`dress/${name}`);

      expect(image.width, name).toBeGreaterThanOrEqual(width);
      expect(image.height - 1, name).toBeGreaterThanOrEqual(height);
    }
  });
});

// where a layer meets the Deep: a fall comes down to it with its last row, a lift leaves from its first
const from = (layer) => layer.from ?? 0;
const lastRow = (layer) => from(layer) + read(layer.name).height;

describe.each([
  ['fall', PB_FALL, { name: 'ride/dp-join-fall', seamOf: lastRow }],
  ['hoist', PB_HOIST, { name: 'ride/dp-join-hoist', seamOf: from }],
])("the Deep's roof on the wall of the %s", (_, { shaft }, { name, seamOf }) => {
  const wall = shaft.layers[0];
  const join = shaft.layers.find((layer) => layer.name === name);
  const image = read(name);

  it('moves with the wall and lies over it', () => {
    expect(join).toMatchObject({ join: true, drifts: wall.drifts });
  });

  it('ends on the very row the wall ends on, whole there and ragged above', () => {
    const count = (row) =>
      Array.from({ length: image.width }, (__, x) => image.alpha(x, row)).filter(Boolean).length;

    expect(seamOf(join)).toBe(seamOf(wall));
    expect(count(image.height - 1)).toBeGreaterThan(count(8));
    expect(count(0)).toBeLessThan(image.width / 10);
  });
});
