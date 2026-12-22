import { existsSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { PAINTED_BACKDROPS } from '../../../../../src/data/backdrops/index.js';
import { floodPieces, loadFlood } from '../../../../../src/render/scene/flood/flood-art.js';

const gameDirectory = new URL('../../../../../', import.meta.url);

const loaders = {
  createImage: () => ({}),
  createCanvas: () => ({}),
  baseUrl: '',
};

describe('the pictures of a flood', () => {
  it('are loaded only by a road that has one, and are all on disk', () => {
    expect(loadFlood(loaders, { folder: 'bokor' })).toBeNull();
    expect(floodPieces(null)).toEqual([]);

    for (const spec of Object.values(PAINTED_BACKDROPS).filter(({ flood }) => flood)) {
      const files = floodPieces(loadFlood(loaders, spec)).map(({ image }) => image.src);
      expect(files).toHaveLength(spec.floodLooks.length + 3);
      expect(files.filter((file) => !existsSync(new URL(file, gameDirectory)))).toEqual([]);
    }
  });

  it('are one sheet for each look the theme names, beside what every look shares', () => {
    const art = loadFlood(loaders, { flood: true, folder: 'pd', floodLooks: ['canal', 'cave'] });

    expect(Object.keys(art.looks)).toEqual(['canal', 'cave']);
    expect(art.looks.cave.image.src).toBe('assets/backdrops/pd/fx/water-cave.png');
    expect(floodPieces(art)).toHaveLength(5);
  });
});
