import { describe, expect, it } from 'vitest';
import {
  GALLERY_DECKS,
  GALLERY_DRESS,
} from '../../../src/data/backdrops/preah-khan-gallery-pieces.js';
import { MISSIONS, MISSION_SPECS } from '../../../src/data/missions/index.js';
import { ROAD_PROP_SPRITES } from '../../../src/data/road-prop-sprites.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const ASSETS = new URL('../../../assets/', import.meta.url);
const backdrop = (name) => readPngAlpha(new URL(`backdrops/preah-khan/${name}.png`, ASSETS));

const at = MISSIONS.findIndex(({ theme }) => theme === 'preahKhan');
const isGalleries = ({ label }) => label === 'The Fallen Galleries';
const spec = MISSION_SPECS[at].zones.find(isGalleries);
const { left } = MISSIONS[at].zones.find(isGalleries);

const floorAt = (x) => groundAt(MISSIONS[at].terrain, left + x);
const between = (from, to) => Array.from({ length: to - from }, (_, i) => from + i);
const firstRowOf = ({ height, alpha }, x) =>
  between(0, height).find((y) => alpha(x, y) > 0) ?? height;

const FLOORS = [
  ['landing-front', 16, 128],
  ['hall-front', 128, 240],
  ['fallen-slab', 240, 272],
  ['low-heap', 320, 384],
  ['low-kerb-west', 384, 512],
  ['low-kerb-east', 544, 656],
  ['court-first-step', 656, 688],
  ['court-west', 688, 804],
  ['court-east', 804, 944],
];

const ROOFS = Object.values(GALLERY_DECKS).map(({ file, walk }, i) => {
  const picture = backdrop(file);
  const { width } = spec.platforms[i];

  return [file, { picture, walk, width, first: (picture.width - width) / 2 }];
});

// a weak stretch hangs with its first stone on the second column of its frame
const WEAK = ['pkSlab', 'pkSlabB'].map((name, i) => {
  const { file, anchorY } = ROAD_PROP_SPRITES[name];
  const [, , width] = spec.fallingPlanks[i];
  const picture = readPngAlpha(new URL(`sprites/lake/${file}`, ASSETS));

  return [name, { picture, walk: anchorY, width, first: 1 }];
});

// a piece stands by its middle, or by its left edge
function laid(name) {
  const [spot, , lift] = spec.dress.find(([, piece]) => piece === name);
  const picture = backdrop(`gallery/${name}`);
  const first = GALLERY_DRESS[name].anchor === 'left' ? spot : spot - picture.width / 2;

  return { picture, first, top: floorAt(spot) - lift - picture.height };
}

describe('what he walks on from the landing to the last tower', () => {
  it.each(FLOORS)('is whole stone on the row his feet stand on: %s', (name, from, to) => {
    const { picture, first, top } = laid(name);
    const open = between(from, to).filter((x) => !picture.alpha(x - first, floorAt(x) - top));

    expect(open).toEqual([]);
    expect(top).toBe(Math.min(...between(from, to).map(floorAt)) - 1);
  });

  it.each([...ROOFS, ...WEAK])(
    'is whole stone there and begins a pixel over it: %s',
    (_, { picture, walk, width, first }) => {
      const columns = between(first, first + width);

      expect(columns.filter((x) => !picture.alpha(x, walk))).toEqual([]);
      expect(Math.min(...columns.map((x) => firstRowOf(picture, x)))).toBe(walk - 1);
    },
  );
});
