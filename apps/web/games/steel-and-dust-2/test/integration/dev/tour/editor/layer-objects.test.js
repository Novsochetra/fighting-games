import { describe, expect, it } from 'vitest';

import { layerObjects } from '../../../../../dev/tour/src/editor/layer-objects.js';
import { showBackdrop } from '../../../../../dev/tour/src/editor/live-mission.js';
import { PAINTED_BACKDROPS } from '../../../../../src/data/backdrops/index.js';
import { MISSIONS } from '../../../../../src/data/missions/index.js';

const TONLE_SAP = 12;
const FOREST_X = MISSIONS[TONLE_SAP].zones.find((zone) => zone.scene === 'forest').left;
const PICTURE = { width: 600, height: 216 };

// Tonle Sap's zone scenes loaded as the game loads them: each layer's picture with its fields on it
function viewOf(spec) {
  const byName = Object.fromEntries(
    Object.entries(spec.scenes).map(([name, scene]) => [
      name,
      {
        layers: scene.layers.map((layer) => ({ ...layer, ready: true, image: PICTURE })),
        fronts: scene.fronts.map((layer) => ({ ...layer, ready: true, image: PICTURE })),
      },
    ]),
  );

  return { backdrops: { tonleSap: { zoneScenes: { byName } } }, drawnTick: 4 };
}

function things(view, cameraX = 0) {
  const spec = PAINTED_BACKDROPS.tonleSap;

  return layerObjects({ theme: 'tonleSap', spec, view, mission: MISSIONS[TONLE_SAP], cameraX });
}

describe("Tonle Sap's painted layers in the editor", () => {
  it('picks each layer of the scenes in view by its path in the backdrop, the fronts on top', () => {
    const found = things(viewOf(PAINTED_BACKDROPS.tonleSap), FOREST_X);
    const front = found.find((thing) => thing.name === 'ts-forest-plants');
    const near = found.find((thing) => thing.name === 'ts-forest-snag');

    expect(front.ref).toEqual({
      doc: 'tonleSap',
      list: 'layers',
      at: ['scenes', 'forest', 'fronts', 3],
    });
    expect(front.box.top).toBe(198);
    expect(front.layer).toBeGreaterThan(near.layer);
    expect(front.mask.solid).toBeGreaterThan(100);
  });

  it('moves a layer in the loaded scene the game draws from, and draws the frame again', () => {
    const view = viewOf(PAINTED_BACKDROPS.tonleSap);
    const spec = structuredClone(PAINTED_BACKDROPS.tonleSap);
    Object.assign(spec.scenes.forest.fronts[3], { shiftX: 51, offsetY: 36 });
    showBackdrop({ handle: { view: () => view } }, 'tonleSap', spec);
    const shown = view.backdrops.tonleSap.zoneScenes.byName.forest.fronts[3];

    expect(shown).toMatchObject({ shiftX: 51, offsetY: 36, name: 'ts-forest-plants' });
    expect(view.drawnTick).toBeNull();
    expect(things(view, FOREST_X).find((thing) => thing.name === 'ts-forest-plants').box.top).toBe(
      36,
    );
  });
});
