import { describe, expect, it } from 'vitest';
import { kitPictures, loadTileKits, tilePieces } from '../../../../src/render/tiles/tile-kits.js';

function load(spec) {
  const loaded = [];
  const loaders = {
    baseUrl: '',
    createCanvas: () => ({}),

    createImage: () => ({
      set src(value) {
        loaded.push(value);
      },
    }),
  };

  return { tiles: loadTileKits(loaders, { folder: 'bokor', ...spec }), loaded };
}

describe('a road’s tile kits', () => {
  it('load a kit’s block tile beside its atlas when the kit has `blocks`', () => {
    const { tiles, loaded } = load({ tileKits: [{ name: 'bk-road', blocks: true }] });

    expect(loaded).toContain('assets/backdrops/bokor/kit-bk-road.png');
    expect(loaded).toContain('assets/backdrops/bokor/block-bk-road.png');
    expect(tiles.kits['bk-road'].shading).toEqual({});
  });

  it('load nothing more for a kit without', () => {
    const { tiles, loaded } = load({ tileKits: ['bk-road', { name: 'bk-steps', rim: 0.3 }] });

    expect(loaded).toEqual([
      'assets/backdrops/bokor/kit-bk-road.png',
      'assets/backdrops/bokor/kit-bk-steps.png',
    ]);
    expect(tiles.kits['bk-road'].block).toBeNull();
  });

  it('count a kit’s block tile among the pieces the loading screen waits for', () => {
    const { tiles } = load({ tileKits: [{ name: 'bk-road', blocks: true }] });

    expect(tilePieces(tiles)).toContain(tiles.kits['bk-road'].block);
    expect(tilePieces(tiles)).toHaveLength(2);
  });

  it('load a kit’s cap beside its block tile when the kit has `caps`, and wait for it too', () => {
    const { tiles, loaded } = load({ tileKits: [{ name: 'bk-heath', blocks: true, caps: true }] });

    expect(loaded).toContain('assets/backdrops/bokor/cap-bk-heath.png');
    expect(tiles.kits['bk-heath'].shading).toEqual({});
    expect(tilePieces(tiles)).toContain(tiles.kits['bk-heath'].cap);
    expect(tilePieces(tiles)).toHaveLength(3);
  });

  it('load a strip kit’s fill and fringe beside its atlas, and wait for them too', () => {
    const { tiles, loaded } = load({
      tileKits: [{ name: 'pd-cut', autotile: true, strip: true, fringe: true, shade: 'pdCut' }],
    });
    const kit = tiles.kits['pd-cut'];

    expect(loaded).toEqual([
      'assets/backdrops/bokor/kit-pd-cut.png',
      'assets/backdrops/bokor/fill-pd-cut.png',
      'assets/backdrops/bokor/fringe-pd-cut.png',
    ]);
    expect(kitPictures(kit)).toEqual([kit.fill, kit.fringe]);
    expect(tilePieces(tiles)).toEqual([kit, kit.fill, kit.fringe]);
    expect(kit.shading).toMatchObject({ strip: true, shade: 'pdCut' });
  });

  it('load a strip kit’s long tops only where it asks for them', () => {
    const { tiles, loaded } = load({
      tileKits: [{ name: 'pd-fields', autotile: true, strip: true, tops: true }],
    });
    const kit = tiles.kits['pd-fields'];

    expect(loaded.at(-1)).toBe('assets/backdrops/bokor/top-pd-fields.png');
    expect(kitPictures(kit)).toEqual([kit.fill, kit.tops]);
  });
});
