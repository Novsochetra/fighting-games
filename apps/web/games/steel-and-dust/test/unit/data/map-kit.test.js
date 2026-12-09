import { describe, expect, it } from 'vitest';
import { mapProblems } from '../../../../../packages/map/src/map-problems.js';
import { VIEW_WIDTH } from '../../../src/config.js';
import { MAP } from '../../../src/data/maps/01-pine-ridge.js';
import { MAP_KIT } from '../../../dev/map-editor/src/map-kit.js';

const withLayer = (id, change) => ({
  ...MAP,
  layers: MAP.layers.map((layer) => (layer.id === id ? change(layer) : layer)),
});
const withZones = (change) =>
  withLayer('zones', (layer) => ({ ...layer, items: change(layer.items) }));

describe("Steel & Dust's map kit", () => {
  it('names a theme, door or raider the game does not have', () => {
    const properties = {
      ...MAP.properties,
      theme: 'moon',
      endWall: 'gate',
      reinforcements: ['elf'],
    };

    expect(mapProblems({ ...MAP, properties }, MAP_KIT)).toEqual([
      'no door gate',
      'no theme moon',
      'the horn sends a elf, no raider',
    ]);
  });

  it('names zones that overlap, are not whole screens or send no one', () => {
    const map = withZones(([first, second, ...rest]) => [
      { ...first, width: VIEW_WIDTH * 1.5 },
      { ...second, x: first.x + 10, props: { waves: [] } },
      ...rest,
    ]);

    expect(mapProblems(map, MAP_KIT)).toEqual([
      'zone 1 is not whole screens',
      'zone 2 overlaps zone 1',
      'zone 2 has no waves',
    ]);
  });

  it('names a wave of no raiders, an unknown one or an unknown ambush', () => {
    const waves = [{ kinds: [] }, { kinds: ['elf'] }, { kinds: ['grunt'], ambush: 'swim' }];
    const map = withZones(([first, ...rest]) => [{ ...first, props: { waves } }, ...rest]);

    expect(mapProblems(map, MAP_KIT)).toEqual([
      'zone 1 wave 1 has no raiders',
      'zone 1 wave 2 sends a elf, no raider',
      'zone 1 wave 3 has no such ambush',
    ]);
  });

  it('names a boss zone wider than a screen or with no boss, and a road with no zones', () => {
    const boss = (zones) => zones.at(-1);
    const map = withZones((zones) => [
      ...zones.slice(0, -1),
      { ...boss(zones), width: VIEW_WIDTH * 2, props: { boss: 'grunt' } },
    ]);

    expect(mapProblems(map, MAP_KIT)).toEqual([
      `zone ${MAP.layers[0].items.length} is a boss's, one screen wide`,
      `zone ${MAP.layers[0].items.length} has no boss grunt`,
    ]);
    expect(
      mapProblems(
        withZones(() => []),
        MAP_KIT,
      ),
    ).toEqual(['the road has no zones']);
  });

  it('names a platform or conveyor missing what it is built from', () => {
    const items = [
      { kind: 'platform', x: 900, props: { width: 80 } },
      { kind: 'conveyor', x: 1200 },
    ];
    const map = withLayer('props', (layer) => ({ ...layer, items }));

    expect(mapProblems(map, MAP_KIT)).toEqual([
      'the platform at 900 has no rise',
      'the platform at 900 has no material',
      'the conveyor at 1200 has no segments',
      'the conveyor at 1200 has no direction',
    ]);
  });
});
