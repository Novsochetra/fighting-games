import { describe, expect, it } from 'vitest';
import { KOH_RONG_SCENES } from '../../../src/data/backdrops/koh-rong-scenes.js';
import { loadZoneScenes } from '../../../src/render/scene/zone-scenes.js';

// Bug: Koh Rong's beach and village asked for a soft cut (`cutBlend`) and a soft handover of their
// sea strips (`airBlend`), but the scenes were loaded without either, so the dusk sea and the night
// sea still met on a straight upright line in the water at world 1602 (round 4, rows 6 and 7)
const loaders = { createImage: () => ({}), baseUrl: '/', createCanvas: () => null };

describe("a scene's soft edges", () => {
  it('are kept as the scenes load', () => {
    const { byName } = loadZoneScenes(loaders, { folder: 'koh-rong', scenes: KOH_RONG_SCENES });

    for (const name of ['beach', 'village']) {
      expect(byName[name].cutBlend).toBe(KOH_RONG_SCENES[name].cutBlend);
      expect(byName[name].airBlend).toBe(KOH_RONG_SCENES[name].airBlend);
    }

    expect(byName.beach.airBlend).toBeGreaterThan(0);
  });

  it('are none on a scene that asks for none', () => {
    const { byName } = loadZoneScenes(loaders, { folder: 'kk', scenes: { hill: {} } });

    expect(byName.hill.cutBlend).toBe(0);
    expect(byName.hill.airBlend).toBe(0);
  });
});
