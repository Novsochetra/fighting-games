import { describe, expect, it } from 'vitest';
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
});
