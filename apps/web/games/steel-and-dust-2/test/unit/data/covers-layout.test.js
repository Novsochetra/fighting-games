import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { hideIn } from '../../../src/data/missions/ambushes.js';
import { coverDress, layoutCovers } from '../../../src/data/missions/covers-layout.js';
import { layoutMission } from '../../../src/data/missions/layout.js';
import { layoutTerrain } from '../../../src/data/missions/terrain.js';

const TELL = { sprite: 'tuft', period: 120, glintRange: 120, burst: 'leaves' };

const ZONE_SPEC = {
  tiles: 'kit',
  screens: 2,
  ground: [
    [200, 0],
    [200, 32],
    [400, 32],
  ],
  platforms: [{ at: 300, width: 64, rise: 48, kind: 'tile', depth: 16 }],
  covers: [
    [120, 'cart', { width: 44, height: 40 }],
    [240, 'lintel', { width: 36, height: 38, where: 6 }],
    [320, 'stack', { width: 30, height: 36, where: 'top', tuft: [6, 2] }],
  ],
  dress: [[10, 'fern']],
  waves: [{ ...hideIn(['assassin', 'knife'], { cover: 120, tell: TELL }), at: 60 }],
};

describe('the covers a zone stands on its road', () => {
  it('are drawn as its own dressing pieces, where a piece would stand', () => {
    expect(coverDress(ZONE_SPEC)).toEqual([
      [120, 'cart'],
      [240, 'lintel', 6],
      [320, 'stack', 'top'],
    ]);
  });

  it('stand on the ground, raised over it or on the deck over the spot, as wide and tall as given', () => {
    const zones = [{ left: 300, right: 1068 }];
    const terrain = layoutTerrain([ZONE_SPEC], zones, 1068);

    expect(layoutCovers([ZONE_SPEC], zones, terrain)).toEqual([
      { x: 420, y: GROUND_Y, halfWidth: 22, height: 40, piece: 'cart', tuft: null },
      { x: 540, y: GROUND_Y - 32 - 6, halfWidth: 18, height: 38, piece: 'lintel', tuft: null },
      { x: 620, y: GROUND_Y - 32 - 48, halfWidth: 15, height: 36, piece: 'stack', tuft: [6, 2] },
    ]);
  });
});

describe('a cover that stirs before its raider', () => {
  const zones = [{ left: 300, right: 1068 }];
  const terrain = layoutTerrain([ZONE_SPEC], zones, 1068);
  const coverOf = (options) =>
    layoutCovers(
      [{ covers: [[120, 'cart', { width: 44, height: 40, ...options }]] }],
      zones,
      terrain,
    )[0];

  it("keeps that it stands before a deck's legs, which one that never stirs does not", () => {
    expect(coverOf({ stir: true, front: true })).toMatchObject({ stir: true, front: true });
    expect(coverOf({ stir: true })).not.toHaveProperty('front');
    expect(coverOf({ front: true })).not.toHaveProperty('front');
  });

  it('keeps how high it hides him, if it is open under its load', () => {
    expect(coverOf({ stir: true, crest: 80 })).toMatchObject({ stir: true, crest: 80 });
    expect(coverOf({ stir: true })).not.toHaveProperty('crest');
  });
});

describe('a mission with a hiding wave', () => {
  const mission = layoutMission(
    {
      name: 'Test',
      theme: 'pineRidge',
      crates: ['ration'],
      zones: [ZONE_SPEC],
      endWall: 'tpDoorBroken',
    },
    0,
  );

  it('finds its cover on the road by its place, and keeps its tell', () => {
    const [wave] = mission.zones[0].waves;

    expect(wave).toMatchObject({ ambush: 'hide', cover: 420, tell: TELL, at: 360 });
  });

  it("lays its covers on the road and among the zone's dressing", () => {
    expect(mission.covers.map(({ x }) => x)).toEqual([420, 540, 620]);
    expect(mission.zones[0].tiles.dress.map(({ name }) => name)).toEqual([
      'fern',
      'cart',
      'lintel',
      'stack',
    ]);
  });
});
