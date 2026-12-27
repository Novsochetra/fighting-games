import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { layoutTerrain } from '../../../src/data/missions/terrain.js';
import { layoutCeilings, layoutZoneTiles } from '../../../src/data/missions/tile-layout.js';

const ZONE = { left: 300, right: 1068 };

describe('a tiled zone', () => {
  it('places its blocks, back walls and dressing in the world', () => {
    const tiles = layoutZoneTiles(
      {
        tiles: 'kit',
        blocks: [[0, 96, 216, 136]],
        backs: [
          [32, 160, 128, 0, 'back-earth'],
          [160, 224, 96, 16, 'back-gallery', { cap: true }],
        ],
        dress: [
          [10, 'fern'],
          [20, 'lamp', 40],
          [30, 'basket', 'top'],
          [40, 'root', 'sky'],
          [50, 'arch', 'behind'],
          [60, 'gong', 'behind', 12],
          [70, 'lamp', 'top', 6],
        ],
      },
      ZONE,
    );

    expect(tiles.kit).toBe('kit');
    expect(tiles.blocks[0]).toEqual({
      from: 300,
      to: 396,
      top: GROUND_Y - 216,
      bottom: 48,
      solid: false,
    });
    expect(tiles.backs.map(({ texture, cap }) => ({ texture, cap }))).toEqual([
      { texture: 'back-earth', cap: false },
      { texture: 'back-gallery', cap: true },
    ]);
    expect(tiles.dress.map((piece) => [piece.x, piece.on, piece.raise, piece.behind])).toEqual([
      [310, 'ground', 0, false],
      [320, 'ground', 40, false],
      [330, 'top', 0, false],
      [340, 'sky', 0, false],
      [350, 'ground', 0, true],
      [360, 'ground', 12, true],
      [370, 'top', 6, false],
    ]);
  });

  it('keeps which end of a back wall is broken stone by stone', () => {
    const wall = [0, 64, 96, 0, 'back-earth'];
    const { backs } = layoutZoneTiles(
      { tiles: 'kit', backs: [[...wall, { ragged: 'right' }], wall] },
      ZONE,
    );

    expect(backs.map(({ ragged }) => ragged)).toEqual(['right', null]);
  });

  it('places its hollows by their undersides, closed again under the screen or on a floor', () => {
    const { hollows } = layoutZoneTiles(
      {
        tiles: 'kit',
        hollows: [
          [16, 64, 24],
          [80, 96, 32, 0],
        ],
      },
      ZONE,
    );

    expect(hollows).toEqual([
      { from: 316, to: 364, bottom: GROUND_Y - 24, floor: GROUND_Y + 56 },
      { from: 380, to: 396, bottom: GROUND_Y - 32, floor: GROUND_Y },
    ]);
    expect(layoutZoneTiles({ tiles: 'kit' }, ZONE).hollows).toEqual([]);
  });

  it('marks what wears a picture of its own (`bare`), which stops a head all the same', () => {
    const spec = {
      tiles: 'kit',
      blocks: [[0, 96, 216, 136, { solid: true, bare: true }]],
      hollows: [[16, 64, 24, -40, { bare: true }]],
    };
    const { blocks, hollows } = layoutZoneTiles(spec, ZONE);

    expect([blocks[0].bare, hollows[0].bare]).toEqual([true, true]);
    expect(layoutCeilings([spec], [ZONE])).toEqual([{ from: 300, to: 396, bottom: 48 }]);
  });

  it('keeps that the underside of a block is painted (`paintedUnder`), and of no other', () => {
    const blocks = [
      [0, 96, 72, 32, { paintedUnder: true }],
      [96, 192, 72, 32],
    ];
    const placed = layoutZoneTiles({ tiles: 'kit', blocks }, ZONE).blocks;

    expect(placed[0].paintedUnder).toBe(true);
    expect('paintedUnder' in placed[1]).toBe(false);
  });

  it('gives the terrain a ceiling only for its solid blocks, and none to a road without', () => {
    const zoneSpec = {
      ground: [[0, 0]],
      blocks: [
        [0, 96, 216, 136],
        [592, 736, 216, 64, { solid: true }],
      ],
    };

    expect(layoutCeilings([zoneSpec], [ZONE])).toEqual([
      { from: 892, to: 1036, bottom: GROUND_Y - 64 },
    ]);
    expect(layoutTerrain([zoneSpec], [ZONE], 1400).ceilings).toHaveLength(1);
    expect('ceilings' in layoutTerrain([{ ground: [[0, 0]] }], [ZONE], 1400)).toBe(false);
  });

  it("keeps how far over the ground a deck's legs stop", () => {
    const terrain = layoutTerrain(
      [{ platforms: [{ at: 10, width: 80, rise: 50, kind: 'oldtimber', legsUp: 20 }] }],
      [ZONE],
      1400,
    );

    expect(terrain.platforms[0]).toMatchObject({ x: 310, y: GROUND_Y - 50, legsUp: 20 });
  });

  it('keeps a deck depth and marks an air gap', () => {
    const terrain = layoutTerrain(
      [
        {
          platforms: [{ at: 10, width: 32, rise: 32, kind: 'tile', depth: 32 }],
          moats: [
            [100, 140, 'air'],
            [200, 240],
          ],
        },
      ],
      [ZONE],
      1400,
    );

    expect(terrain.platforms[0].depth).toBe(32);
    expect(terrain.water.map((span) => Boolean(span.air))).toEqual([true, false]);
  });
});
