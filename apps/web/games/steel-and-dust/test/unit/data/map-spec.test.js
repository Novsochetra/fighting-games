import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { layoutMission } from '../../../src/data/missions/layout.js';
import { specOfMap } from '../../../src/data/missions/map-spec.js';

const zone = (x, screens, props) => ({ kind: 'zone', x, width: screens * VIEW_WIDTH, props });

const MAP = {
  format: 'arcade-map',
  version: 1,
  kit: 'steel-and-dust',
  name: 'Test Road',
  properties: {
    theme: 'pineRidge',
    boss: 'khan',
    reinforcements: [],
    crates: ['ration'],
    endWall: 'pineRidgeDoor',
  },
  layers: [
    {
      id: 'zones',
      type: 'regions',
      items: [
        zone(300, 2, { waves: [{ kinds: ['grunt'] }, { kinds: ['knife'], ambush: 'drop' }] }),
        zone(1500, 1, { label: 'Gate', boss: 'khan' }),
      ],
    },
    { id: 'ground', type: 'ground', paths: [{ points: [100, 0, 140, 20, 200, 0] }] },
    { id: 'water', type: 'regions', items: [{ kind: 'moat', x: 1400, width: 40 }] },
    {
      id: 'props',
      type: 'objects',
      items: [
        { kind: 'platform', x: 500, props: { width: 80, rise: 30, material: 'planks' } },
        { kind: 'tree', x: 1200 },
        { kind: 'conveyor', x: 1550, props: { segments: 2, direction: -1 } },
        { kind: 'spike-trap', x: 1320 },
      ],
    },
  ],
};

describe('reading a mission from its map', () => {
  const spec = specOfMap(MAP);

  it('takes the name and properties, and the ground paths on the road as they are', () => {
    expect(spec).toMatchObject({ name: 'Test Road', theme: 'pineRidge', boss: 'khan' });
    expect(spec.paths).toEqual([
      [
        [100, 0],
        [140, 20],
        [200, 0],
      ],
    ]);
  });

  it('turns each zone region into a zone spec standing where the map puts it', () => {
    expect(
      spec.zones.map(({ left, screens, label, boss }) => [left, screens, label, boss]),
    ).toEqual([
      [300, 2, undefined, undefined],
      [1500, undefined, 'Gate', 'khan'],
    ]);
    expect(spec.zones[0].waves).toEqual([
      { kinds: ['grunt'], ambush: null },
      { kinds: ['knife'], ambush: 'drop' },
    ]);
  });

  it('gives what stands before a zone right wall to that zone, at an offset from its left', () => {
    expect(spec.zones[0]).toMatchObject({
      platforms: [{ at: 200, width: 80, rise: 30, kind: 'planks' }],
    });
    expect(spec.zones[1]).toMatchObject({
      trees: [-300],
      spikeTraps: [-180],
      moats: [[-100, -60]],
      conveyors: [{ at: 50, segments: 2, direction: -1 }],
    });
  });

  it('lays the road out at the spots the map gives', () => {
    const mission = layoutMission(spec, 0);

    expect(mission.zones.map((laid) => laid.left)).toEqual([300, 1500]);
    expect(mission.trees.map((tree) => tree.x)).toEqual([1200]);
    expect(mission.terrain.water).toEqual([expect.objectContaining({ from: 1400, to: 1440 })]);
    expect(mission.terrain.platforms).toEqual([expect.objectContaining({ x: 500, width: 80 })]);
    expect(mission.terrain.heights[140]).toBe(mission.terrain.heights[0] - 20);
    expect(mission).not.toHaveProperty('paths');
  });
});
