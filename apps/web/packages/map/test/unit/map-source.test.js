import { describe, expect, it } from 'vitest';
import { mapSource, orderMap } from '../../src/map-source.js';

const SCRAMBLED = {
  layers: [
    {
      items: [{ props: { rise: 2, width: 9 }, x: 4, kind: 'platform', extra: true }],
      id: 'props',
      type: 'objects',
    },
    { paths: [{ points: [0, 0, 4, 2], note: 'hill' }], type: 'ground', id: 'road' },
  ],
  name: 'Road',
  kit: 'test',
  version: 1,
  format: 'arcade-map',
};

describe('writing a map file', () => {
  it('puts the keys it knows in a fixed order, the rest after them and props as they came', () => {
    const map = orderMap(SCRAMBLED);

    expect(Object.keys(map)).toEqual(['format', 'version', 'kit', 'name', 'layers']);
    expect(Object.keys(map.layers[0])).toEqual(['id', 'type', 'items']);
    expect(Object.keys(map.layers[0].items[0])).toEqual(['kind', 'x', 'props', 'extra']);
    expect(Object.keys(map.layers[0].items[0].props)).toEqual(['rise', 'width']);
    expect(Object.keys(map.layers[1].paths[0])).toEqual(['note', 'points']);
  });

  it('writes the same file for the same map, however its keys were ordered', () => {
    expect(mapSource(SCRAMBLED)).toBe(mapSource(orderMap(SCRAMBLED)));
  });

  it('writes a module that exports the map under the name asked for', async () => {
    const source = mapSource(SCRAMBLED, 'ROAD');
    const module = await import(`data:text/javascript,${encodeURIComponent(source)}`);

    expect(source.startsWith('export const ROAD = {"format":"arcade-map"')).toBe(true);
    expect(module.ROAD).toEqual(SCRAMBLED);
  });
});
