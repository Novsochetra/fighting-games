import { describe, expect, it } from 'vitest';
import { MAP_VERSION } from '../../src/map-format.js';
import { upgradeMap } from '../../src/upgrade-map.js';

describe('bringing an older map up to the current format', () => {
  it('leaves a map of the current version as it is', () => {
    const map = { name: 'Road', version: MAP_VERSION, layers: [] };

    expect(upgradeMap(map)).toBe(map);
  });

  it('runs each step from the map version on, in order', () => {
    const steps = {
      1: (map) => ({ ...map, layers: [...map.layers, 'tiles'] }),
      2: (map) => ({ ...map, layers: [...map.layers, 'regions'] }),
    };

    expect(upgradeMap({ name: 'Road', version: 1, layers: [] }, { steps, to: 3 })).toEqual({
      name: 'Road',
      version: 3,
      layers: ['tiles', 'regions'],
    });
  });

  it('refuses a map newer than it knows, or one it has no step for', () => {
    expect(() => upgradeMap({ name: 'Road', version: MAP_VERSION + 1 })).toThrow(
      `The map Road is version ${MAP_VERSION + 1}, newer than ${MAP_VERSION}.`,
    );
    expect(() => upgradeMap({ name: 'Road', version: 1 }, { steps: {}, to: 2 })).toThrow(
      'No way to bring a version 1 map up to 2.',
    );
  });
});
