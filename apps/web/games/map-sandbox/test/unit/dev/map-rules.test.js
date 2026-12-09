import { describe, expect, it } from 'vitest';
import { mapProblems } from '../../../../../packages/map/src/map-problems.js';
import { MAP_KIT } from '../../../dev/map-editor/src/map-kit.js';
import { MAPS } from '../../../src/data/maps/index.js';

const withProps = (map, items) => ({
  ...map,
  layers: map.layers.map((layer) => (layer.id === 'props' ? { ...layer, items } : layer)),
});

describe("the sandbox's maps", () => {
  it('break no rule of the format or the sandbox', () => {
    for (const map of MAPS) {
      expect(mapProblems(map, MAP_KIT), map.name).toEqual([]);
    }
  });

  it('need one flag, scenery in its lanes and tiles it has art for', () => {
    const [meadow] = MAPS;
    const ground = meadow.layers[0];
    const painted = {
      ...meadow,
      layers: [{ ...ground, data: [7, ...ground.data.slice(1)] }, ...meadow.layers.slice(1)],
    };

    expect(mapProblems(withProps(meadow, [{ kind: 'bush', x: 9, depth: 3 }]), MAP_KIT)).toEqual([
      'the map needs one flag to reach, not 0',
      'the bush at x 9 stands in no lane from 0 to 2',
    ]);
    expect(mapProblems(painted, MAP_KIT)).toEqual([
      'ground has tile 7, which the sandbox has no art for',
    ]);
  });
});
