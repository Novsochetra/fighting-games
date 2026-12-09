import { describe, expect, it } from 'vitest';
import { itemsOf, layerOf, pairsOf, pathsOf } from '../../src/map-layers.js';

const MAP = {
  layers: [
    { id: 'props', type: 'objects', items: [{ kind: 'tree', x: 4 }] },
    { id: 'road', type: 'ground', paths: [{ points: [0, 0, 10, 4, 20, 0] }] },
  ],
};

describe('reading the layers of a map', () => {
  it('finds a layer and its items by id, and nothing for a layer the map leaves out', () => {
    expect(layerOf(MAP, 'props').type).toBe('objects');
    expect(itemsOf(MAP, 'props')).toEqual([{ kind: 'tree', x: 4 }]);
    expect(layerOf(MAP, 'water')).toBeNull();
    expect(itemsOf(MAP, 'water')).toEqual([]);
  });

  it('reads flat ground points as [x, height] pairs', () => {
    expect(pairsOf([0, 0, 10, 4])).toEqual([
      [0, 0],
      [10, 4],
    ]);
    expect(pathsOf(MAP, 'road')).toEqual([
      [
        [0, 0],
        [10, 4],
        [20, 0],
      ],
    ]);
    expect(pathsOf(MAP, 'water')).toEqual([]);
  });
});
