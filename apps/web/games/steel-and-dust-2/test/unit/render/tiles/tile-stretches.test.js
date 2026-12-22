import { describe, expect, it } from 'vitest';
import { stretchShading } from '../../../../src/render/tiles/stretch-shading.js';
import { isLive } from '../../../../src/render/tiles/stretch-pieces.js';
import { tileStretches } from '../../../../src/render/tiles/tile-stretches.js';

const tiles = { kits: { stone: { ready: true, image: 'atlas', shading: {} } } };
const zone = (left, extra = {}) => ({ left, right: left + 768, tiles: { kit: 'stone' }, ...extra });
const mission = {
  length: 3504,
  zones: [zone(300, { exit: { kind: 'lift' } }), zone(1368), zone(2436)],
};
const spansAt = (cameraX) =>
  tileStretches(mission, tiles, cameraX).map(({ from, to }) => [from, to]);

describe('the stretches of tiled ground', () => {
  it('run from the middle of the road before a zone to the middle of the road after it', () => {
    expect(spansAt(2200)).toEqual([
      [1068, 2286],
      [2286, 3888],
    ]);
  });

  it('give the road a ride skips wholly to the zone the ride reaches', () => {
    expect(spansAt(1000)).toEqual([
      [-384, 1068],
      [1068, 2286],
    ]);
  });

  it('are left out until their kit has loaded', () => {
    const loading = { kits: { stone: { ready: false } } };

    expect(tileStretches(mission, loading, 1000)).toEqual([]);
    expect(tileStretches(mission, null, 1000)).toEqual([]);
  });

  it('wait for a kit’s block sheet, and lay the kit’s own cells if it never loads', () => {
    const withBlock = (block) => ({ kits: { stone: { ...tiles.kits.stone, block } } });
    const blocksOf = (kits) => tileStretches(mission, kits, 1000).map(({ block }) => block);

    expect(blocksOf(withBlock({ ready: false, settled: false }))).toEqual([]);
    expect(blocksOf(withBlock({ ready: true, settled: true, image: 'blocks' }))).toEqual([
      'blocks',
      'blocks',
    ]);
    expect(blocksOf(withBlock({ ready: false, settled: true }))).toEqual([null, null]);
    expect(blocksOf(tiles)).toEqual([null, null]);
  });

  it('wait for a kit’s cap, and leave the wall’s own top if it or the block tile never loads', () => {
    const block = { ready: true, settled: true, image: 'blocks' };
    const withCap = (cap, ofBlock = block) => ({
      kits: { stone: { ...tiles.kits.stone, block: ofBlock, cap } },
    });
    const capsOf = (kits) => tileStretches(mission, kits, 1000).map(({ cap }) => cap);

    expect(capsOf(withCap({ ready: false, settled: false }))).toEqual([]);
    expect(capsOf(withCap({ ready: true, settled: true, image: 'cap' }))).toEqual(['cap', 'cap']);
    expect(capsOf(withCap({ ready: false, settled: true }))).toEqual([null, null]);

    const noBlock = { ready: false, settled: true };
    expect(capsOf(withCap({ ready: true, settled: true, image: 'cap' }, noBlock))).toEqual([
      null,
      null,
    ]);
  });
});

describe('the shading of a stretch', () => {
  const shade = { color: 'teal', rim: 'gold', kits: { earth: 'brown' } };

  it("darkens a kit of its own material toward that material's shade", () => {
    expect(stretchShading({ depthShade: 0.1, shade: 'earth' }, shade)).toEqual({
      depthShade: 0.1,
      shade: 'earth',
      color: 'brown',
      rimColor: 'gold',
    });
  });

  it("darkens any other kit toward the road's own shade", () => {
    expect(stretchShading({ depthShade: 0.1 }, shade).color).toBe('teal');
    expect(stretchShading({ shade: 'slate' }, { color: 'teal' }).color).toBe('teal');
  });
});

describe('a piece of dressing drawn each frame', () => {
  const art = (extra = {}) => ({ awake: null, bolts: null, frames: [], ...extra });

  it('is one that plays, wakes, sways or stands before one of those (`live`)', () => {
    expect(isLive({ art: art({ frames: [{}] }) })).toBe(true);
    expect(isLive({ art: art({ live: true }) })).toBe(true);
    expect(isLive({ art: art(), sways: true })).toBe(true);
    expect(isLive({ art: art() })).toBe(false);
  });
});
