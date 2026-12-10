import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { missionAt } from '../../../src/data/missions/index.js';
import { screensInSpan } from '../../../dev/map-editor/src/art/stage-art.js';
import { stageOfMap } from '../../../dev/map-editor/src/art/stage-of-map.js';
import { MAPS } from '../../../dev/map-editor/src/maps.js';

const withoutZones = (map) => ({
  ...map,
  layers: map.layers.map((layer) => (layer.id === 'zones' ? { ...layer, items: [] } : layer)),
});

describe('the road the editor draws under a Steel & Dust map', () => {
  it('lays out every map as the game lays out its mission', () => {
    MAPS.forEach(({ map }, index) => {
      const { mission, world } = stageOfMap(map, index);

      expect(mission.length).toBe(missionAt(index).length);
      expect(mission.theme).toBe(missionAt(index).theme);
      expect(world.terrain).toBe(mission.terrain);
      expect(world.trees).toHaveLength(missionAt(index).trees.length);
    });
  });

  it('draws nothing for a map the game cannot lay out yet, or one with no painted road', () => {
    const map = MAPS[0].map;
    const unpainted = { ...map, properties: { ...map.properties, theme: 'nowhere' } };

    expect(stageOfMap(withoutZones(map), 0)).toBeNull();
    expect(stageOfMap(unpainted, 0)).toBeNull();
  });

  it('picks the screens of the road the view spans, none before it starts or past its end', () => {
    const length = VIEW_WIDTH * 4;

    expect(screensInSpan({ left: VIEW_WIDTH * 1.5, right: VIEW_WIDTH * 3.2 }, length)).toEqual([
      1, 2, 3,
    ]);
    expect(screensInSpan({ left: -500, right: 10 }, length)).toEqual([0]);
    expect(screensInSpan({ left: VIEW_WIDTH * 5, right: VIEW_WIDTH * 6 }, length)).toEqual([]);
  });
});
