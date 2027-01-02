import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { PAINTED_BACKDROPS } from '../../../src/data/backdrops/index.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { pngSize } from '../../support/png-size.js';

const BACKDROPS = join(import.meta.dirname, '../../../assets/backdrops');
const TILE_ROADS = MISSIONS.filter((mission) => PAINTED_BACKDROPS[mission.theme].tileKits);
const file = (folder, name) => join(BACKDROPS, folder, `${name}.png`);

// a kit is one atlas of 8 x 8 cells of 16 px, an autotile kit's with rows of odd stones and edges
function expectKitAtlas(folder, kit) {
  const { width, height } = pngSize(file(folder, kit.file ?? `kit-${kit.name ?? kit}`));

  expect(width, kit.name ?? kit).toBe(128);
  expect(kit.autotile ? [128, 144, 176] : [128], kit.name ?? kit).toContain(height);
}

// the lake and the pool of the Tonle Sap are crossed on boats and a raft, over the painted boardwalk
const isLaid = (mission, zone) =>
  PAINTED_BACKDROPS[mission.theme].crossSection === false || Boolean(zone.tiles);

describe.skipIf(!TILE_ROADS.length)('the scenes of a road built of tiles', () => {
  it('give every zone a scene with a far plate, and a kit', () => {
    for (const mission of TILE_ROADS) {
      const { scenes, tileKits } = PAINTED_BACKDROPS[mission.theme];
      const kits = tileKits.map((kit) => kit.name ?? kit);
      for (const zone of mission.zones.filter((one) => isLaid(mission, one))) {
        const label = `${mission.name} ${zone.label}`;
        expect(scenes[zone.scene]?.plate, label).toBeDefined();
        expect(kits, label).toContain(zone.tiles?.kit);
      }
    }
  });

  it('find every plate, layer, kit, deck and piece of dressing on disk', () => {
    for (const mission of TILE_ROADS) {
      const backdrop = PAINTED_BACKDROPS[mission.theme];
      const { folder, scenes } = backdrop;
      const names = [
        ...Object.values(scenes).flatMap((scene) => [
          scene.plate.name,
          ...scene.layers.map((layer) => layer.name),
          ...scene.fronts.map((layer) => layer.name),
        ]),
        ...(backdrop.backTextures ?? []),
        ...Object.values(backdrop.decks ?? {}).map((deck) => deck.file),
        ...Object.entries(backdrop.dress).map(([name, piece]) => piece.file ?? `dress/${name}`),
      ];
      for (const name of names) {
        expect(pngSize(file(folder, name)).width, name).toBeGreaterThan(0);
      }

      backdrop.tileKits.forEach((kit) => expectKitAtlas(folder, kit));
    }
  });

  it('dress every zone only with pieces the road lists', () => {
    for (const mission of TILE_ROADS) {
      const { dress } = PAINTED_BACKDROPS[mission.theme];
      for (const piece of mission.zones.flatMap((zone) => zone.tiles?.dress ?? [])) {
        expect(dress[piece.name], `${mission.name} ${piece.name}`).toBeDefined();
      }
    }
  });
});
