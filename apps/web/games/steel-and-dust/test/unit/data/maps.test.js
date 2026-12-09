import { readdirSync } from 'node:fs';
import path from 'node:path';
import { describe, expect, it } from 'vitest';
import { mapProblems } from '../../../../../packages/map/src/map-problems.js';
import { orderMap } from '../../../../../packages/map/src/map-source.js';
import { MAP_KIT } from '../../../dev/map-editor/src/map-kit.js';

const MAPS = path.join(import.meta.dirname, '../../../src/data/maps');
const files = readdirSync(MAPS).sort();
const maps = await Promise.all(
  files.map(async (file) => [file, (await import(path.join(MAPS, file))).MAP]),
);

describe("the missions' maps", () => {
  it('are twelve, in the order they are played', () => {
    expect(files).toHaveLength(12);
    expect(files.map((file) => file.slice(0, 2))).toEqual(
      Array.from({ length: 12 }, (_, i) => String(i + 1).padStart(2, '0')),
    );
  });

  for (const [file, map] of maps) {
    it(`keeps ${file} to the shared format and the game's kit`, () => {
      expect(mapProblems(map, MAP_KIT)).toEqual([]);
    });

    it(`keeps ${file} in the key order the map editor writes`, () => {
      expect(JSON.stringify(map)).toBe(JSON.stringify(orderMap(map)));
    });
  }
});
