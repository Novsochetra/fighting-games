import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { PAINTED_BACKDROPS } from '../../../src/data/backdrops/index.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { sceneSpan } from '../../../src/render/scene/zone-scenes.js';
import { pngSize } from '../../support/png-size.js';

const BACKDROPS = join(import.meta.dirname, '../../../assets/backdrops');
// a road laid from tile kits frames its zones with plates, canopies and low fronts of its own
// sizes (tile-road-scenes.test.js)
const withScenes = MISSIONS.filter(
  (mission) =>
    PAINTED_BACKDROPS[mission.theme].scenes &&
    PAINTED_BACKDROPS[mission.theme].crossSection !== false,
);
const layersOf = (scene) => [
  ...scene.layers.map((layer) => ({ ...layer, plane: 'back' })),
  ...scene.fronts.map((layer) => ({ ...layer, plane: 'front' })),
];

describe('the zone scenes of a road', () => {
  it('give the Tonle Sap and Phnom Kulen a scene of their own in every zone', () => {
    expect(withScenes.map((mission) => mission.theme)).toEqual(['tonleSap', 'phnomKulen']);
    for (const mission of withScenes) {
      const { scenes } = PAINTED_BACKDROPS[mission.theme];
      for (const zone of mission.zones) {
        expect(scenes[zone.scene], `${mission.name} ${zone.label}`).toBeDefined();
      }
    }
  });

  it('find every layer on disk, as tall as the view, behind the fight or before it', () => {
    for (const mission of withScenes) {
      const { folder, scenes } = PAINTED_BACKDROPS[mission.theme];
      for (const layer of Object.values(scenes).flatMap(layersOf)) {
        const { width, height } = pngSize(join(BACKDROPS, folder, `${layer.name}.png`));
        expect(height, layer.name).toBe(216);
        expect(width, layer.name).toBeGreaterThanOrEqual(256);
        expect(layer.parallax < 1, layer.name).toBe(layer.plane === 'back');
      }
    }
  });

  it('fit each layer inside its zone, so no scene spills into the next', () => {
    for (const mission of withScenes) {
      const { folder, scenes } = PAINTED_BACKDROPS[mission.theme];
      mission.zones.forEach((zone, index) => {
        const span = sceneSpan(mission, index);
        for (const layer of layersOf(scenes[zone.scene])) {
          const { width } = pngSize(join(BACKDROPS, folder, `${layer.name}.png`));
          expect(width, `${zone.label} ${layer.name}`).toBeLessThanOrEqual(
            (span.to - span.from) * layer.parallax,
          );
        }
      });
    }
  });

  it('light their lamps inside the layer they burn in', () => {
    for (const mission of withScenes) {
      const { folder, scenes } = PAINTED_BACKDROPS[mission.theme];
      for (const layer of Object.values(scenes).flatMap(layersOf)) {
        const { width, height } = pngSize(join(BACKDROPS, folder, `${layer.name}.png`));
        for (const [x, y] of layer.lights ?? []) {
          expect(x >= 0 && x < width && y >= 0 && y < height, `${layer.name} ${x},${y}`).toBe(true);
        }
      }
    }
  });
});
