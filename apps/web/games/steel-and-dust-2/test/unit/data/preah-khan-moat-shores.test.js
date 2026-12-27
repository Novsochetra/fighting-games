import { describe, expect, it } from 'vitest';
import { PAINTED_THEMES } from '../../../src/art/painted-themes/index.js';
import { COURT_SCENE } from '../../../src/data/backdrops/preah-khan-court-scene.js';
import { MOAT_SCENE } from '../../../src/data/backdrops/preah-khan-moat-scene.js';
import { BOAT_KINDS } from '../../../src/data/boats.js';
import { FX_SPRITES } from '../../../src/data/fx-sprites.js';
import { POOL_LEVEL } from '../../../src/data/missions/moats.js';
import { LILY_MOAT } from '../../../src/data/missions/specs/23-preah-khan-moat.js';
import { VIEW_WIDTH } from '../../../src/config.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const ASSETS = new URL('../../../assets/backdrops/preah-khan/', import.meta.url);
const pictureOf = (name) => readPngAlpha(new URL(`${name}.png`, ASSETS));
const layerOf = (name) =>
  [...MOAT_SCENE.layers, ...MOAT_SCENE.fronts].find((layer) => layer.name === `moat/${name}`);
const upTo = (count) => Array.from({ length: count }, (_, i) => i);

// the lowest painted row of every column, or undefined where there is none
const feetOf = ({ width, height, alpha }) =>
  upTo(width).map((x) => upTo(height).findLast((row) => alpha(x, row) > 0));

describe('where the water of the Lily Moat ends', () => {
  // the ripples of each quay, and which of their columns lies against the stones
  const near = pictureOf('moat/near-quay-ripples');
  const far = pictureOf('moat/far-quay-foot');
  const before = LILY_MOAT.lake[1] - layerOf('far-quay-foot').shiftX;
  const ENDS = {
    near: upTo(near.height).map((row) => upTo(near.width).filter((x) => near.alpha(x, row)).length),
    far: upTo(far.height).map((row) => upTo(before).filter((x) => far.alpha(x, row)).length),
  };

  // Bug: the sun's strokes and the likeness of the stones all ended on one upright column.
  it.each(Object.keys(ENDS))('ends in ripples of many lengths at the %s quay', (quay) => {
    const lengths = ENDS[quay];
    const alike = lengths.filter(
      (length, row) => length === lengths[row - 1] && length === lengths[row - 2],
    );

    expect(alike).toEqual([]);
    expect(new Set(lengths).size).toBeGreaterThan(6);
  });

  // Bug: the last leaf lay on the stones of the steps, where no water was.
  it('has water under every leaf and flower before the far quay, wherever the camera is', () => {
    const [leaves, foot] = ['lotus-landing', 'far-quay-foot'].map(layerOf);
    const lowest = feetOf(pictureOf(leaves.name));
    const dry = upTo(480).flatMap((i) => {
      const camera = 260 + i;
      const left = Math.round(leaves.shiftX - leaves.parallax * camera);

      return lowest
        .map((row, x) => ({ row, x: left + x, on: left + x + camera - foot.shiftX }))
        .filter(({ row, x, on }) => row !== undefined && x >= 0 && x < VIEW_WIDTH && on >= before)
        .filter(({ row, on }) => {
          const down = leaves.offsetY - leaves.bob + row - foot.offsetY;

          return on >= far.width || (down < far.height && far.alpha(on, down) < 255);
        });
    });

    expect(dry).toEqual([]);
  });

  // Bug: the water under the near quay was lighter and greyer than the lake beside it.
  it('has the tones of the painted lake in the pool before the near quay', () => {
    const { offsetY } = layerOf('water-near');
    const lake = pictureOf('moat/water-near');
    const { fade } = PAINTED_THEMES.preahKhan.pools.moat;
    const STEP = 3;
    const middle = (values) => values.sort((one, other) => one - other)[values.length >> 1];
    const lakeAt = (row) =>
      [0, 1, 2].map((part) => middle(upTo(lake.width).map((x) => lake.rgb(x, row)[part])));

    fade.forEach((color, step) => {
      const ours = [1, 3, 5].map((at) => parseInt(color.slice(at, at + 2), 16));
      const apart = lakeAt(POOL_LEVEL - offsetY + step * STEP).map((part, i) =>
        Math.abs(part - ours[i]),
      );

      expect(Math.max(...apart), color).toBeLessThanOrEqual(4);
    });
  });

  // Bug: the court's far trees came in half seen through over the moat's wall and water.
  it('lies before the far wood of the court', () => {
    const wood = COURT_SCENE.layers.find(({ name }) => name === 'court/far-wood');

    expect(layerOf('far-bank').order).toBeGreaterThan(wood.order ?? wood.parallax);
    expect(layerOf('far-bank').order).toBeLessThan(layerOf('water-mid').parallax);
  });

  it('puts no light on the raft but the evening that is painted on her logs', () => {
    expect(BOAT_KINDS.ropeRaft.boards).toEqual([]);
  });
});

describe('the splash of whoever falls in the Lily Moat', () => {
  // Bug: every frame ended on one level row, a ruled line on the water and over the likeness of the stump.
  it('leaves the water in short strokes, never on one long line', () => {
    const LONG = 16;
    const { frameWidth, frames } = FX_SPRITES.pkMoatSplash;
    const feet = feetOf(readPngAlpha(new URL('../../sprites/fx/pkMoatSplash.png', ASSETS)));
    const lines = upTo(frames * frameWidth).filter(
      (x) => feet[x] !== undefined && upTo(LONG).every((i) => feet[x + i] === feet[x]),
    );

    expect(new Set(lines.map((x) => Math.floor(x / frameWidth)))).toEqual(new Set());
  });
});
