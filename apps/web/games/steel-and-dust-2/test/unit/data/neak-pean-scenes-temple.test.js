import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { CAUSEWAY_SCENE } from '../../../src/data/backdrops/neak-pean-scene-causeway.js';
import { CONDUIT_SCENE } from '../../../src/data/backdrops/neak-pean-scene-conduit.js';
import { ISLAND_SCENE } from '../../../src/data/backdrops/neak-pean-scene-island.js';
import { POOLS_SCENE } from '../../../src/data/backdrops/neak-pean-scene-pools.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { readPngAlpha } from '../../support/png-alpha.js';
import { pngSize } from '../../support/png-size.js';

const FOLDER = fileURLToPath(new URL('../../../assets/backdrops/neak-pean/', import.meta.url));
const mission = MISSIONS.find(({ theme }) => theme === 'neakPean');
const SCENES = { pools: POOLS_SCENE, conduit: CONDUIT_SCENE, island: ISLAND_SCENE };
const piecesOf = ({ plate, layers, fronts }) => [plate, ...layers, ...fronts];

describe('the scenery of the pools, the conduit and the island', () => {
  it('finds every picture on disk, as tall as the view and no narrower than it', () => {
    for (const [zone, scene] of Object.entries(SCENES)) {
      for (const { name } of piecesOf(scene)) {
        const { width, height } = pngSize(join(FOLDER, `${name}.png`));
        expect(height, `${zone} ${name}`).toBe(216);
        expect(width, `${zone} ${name}`).toBeGreaterThanOrEqual(384);
      }
    }
  });

  it('lays what is far behind the road and what is near before it', () => {
    for (const [zone, { layers, fronts }] of Object.entries(SCENES)) {
      expect(
        layers.every(({ parallax }) => parallax <= 1),
        zone,
      ).toBe(true);
      expect(
        fronts.every(({ parallax }) => parallax > 1),
        zone,
      ).toBe(true);
    }
  });

  it('fades in whatever would stand over the zone before its own', () => {
    const behind = [...POOLS_SCENE.layers, ...CONDUIT_SCENE.layers].filter(
      ({ name, parallax }) => parallax < 1 || name.startsWith('conduit'),
    );

    for (const layer of behind) {
      expect(Boolean(layer.fade), layer.name).toBe(true);
    }
  });

  it('begins the wood whole behind the giant, whose trunk hides where the lake ends', () => {
    const giant = POOLS_SCENE.layers.find(({ name }) => name === 'pool-stand');
    const { width, alpha } = readPngAlpha(join(FOLDER, 'pool-stand.png'));
    const [causeway, pools] = [mission.zones[2], mission.zones[3]];
    const column = causeway.left + CAUSEWAY_SCENE.cutAt - (pools.left + giant.shiftX);

    expect(width).toBeGreaterThan(column);
    for (let row = 0; row < 160; row += 1) {
      expect(alpha(column, row), `row ${row}`).toBe(255);
    }

    for (const { fade } of POOLS_SCENE.layers.filter(({ parallax }) => parallax < 1)) {
      expect(fade).toBe('ends');
    }
  });

  it('keeps the standing stone off the rides, where only far scenery shows', () => {
    const standing = Object.values(SCENES)
      .flatMap(({ layers }) => layers)
      .filter(({ parallax }) => parallax === 1);

    for (const layer of standing) {
      expect(layer.ride, layer.name).toBe(false);
    }
  });
});
