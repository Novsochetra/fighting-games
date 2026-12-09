import { describe, expect, it } from 'vitest';
import { makePrefab, stampPrefab } from '../../../src/edit/prefabs.js';
import { testMap } from '../../support/test-map.js';

describe('prefabs', () => {
  const prefab = makePrefab(testMap(), {
    name: 'Hill and deck',
    items: [{ layer: 'props', index: 1 }],
    paths: [{ layer: 'ground', path: 0 }],
  });

  it('keep their pieces from the left of the first one', () => {
    expect(prefab).toEqual({
      name: 'Hill and deck',
      items: [{ layer: 'props', item: { kind: 'deck', x: 200 } }],
      paths: [{ layer: 'ground', points: [0, 0, 40, 40, 80, 40, 120, 0] }],
    });
  });

  it('stamp their pieces at a spot, onto the layers they came from', () => {
    const map = stampPrefab(testMap(), prefab, 1000);

    expect(map.layers[2].items[2]).toEqual({ kind: 'deck', x: 1200 });
    expect(map.layers[1].paths[1]).toEqual({ points: [1000, 0, 1040, 40, 1080, 40, 1120, 0] });
    expect(map.layers[0]).toEqual(testMap().layers[0]);
  });
});
