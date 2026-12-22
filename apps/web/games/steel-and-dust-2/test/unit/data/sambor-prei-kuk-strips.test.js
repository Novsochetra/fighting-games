import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { SAMBOR_PREI_KUK } from '../../../src/data/backdrops/sambor-prei-kuk.js';
import { SAMBOR_PREI_KUK as MISSION } from '../../../src/data/missions/specs/22-sambor-prei-kuk.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { zoneCut } from '../../../src/render/scene/zone-cut.js';
import { layerShare } from '../../../src/render/scene/layer-share.js';
import { layersOfPlane, layerTiles } from '../../../src/render/scene/zone-scenes.js';
import { pngSize } from '../../support/png-size.js';

const FOLDER = join(import.meta.dirname, '../../../assets/backdrops/sambor-prei-kuk');
const VIEW = 384;
// a zone's scenery shows from the moment it starts to fade in until the next zone's has taken over
const FROM = -342;
const AFTER = 150 - VIEW / 2;

describe('the scenery of the western zones of Sambor Prei Kuk', () => {
  it.each(['forest', 'raft', 'moat', 'ravine'])(
    'is painted from edge to edge in the %s for as long as it shows',
    (name) => {
      const zone = MISSION.zones.find((each) => each.scene === name);
      const to = zone.screens * VIEW + AFTER;
      const strips = SAMBOR_PREI_KUK.scenes[name].layers.filter(
        (layer) => !layer.once && !layer.drift,
      );
      const bare = strips.filter(({ name: file, parallax, shiftX = 0 }) => {
        const { width } = pngSize(join(FOLDER, `${file}.png`));

        return shiftX > FROM * parallax || shiftX - to * parallax + width < VIEW;
      });

      expect(bare.map((layer) => layer.name)).toEqual([]);
    },
  );
});

const ROAD = MISSIONS.find((mission) => mission.theme === 'samborPreiKuk');
const pictured = (layer) => ({ ...layer, image: pngSize(join(FOLDER, `${layer.name}.png`)) });
const SCENES = Object.fromEntries(
  Object.entries(SAMBOR_PREI_KUK.scenes).map(([name, scene]) => [
    name,
    { ...scene, layers: scene.layers.map(pictured), fronts: (scene.fronts ?? []).map(pictured) },
  ]),
);
const zoneScenes = { byName: SCENES };

const cutAway = (cut, cameraX) => Boolean(cut) && (cut.to <= cameraX || cut.from >= cameraX + VIEW);

const shownAt = (cameraX) =>
  ['back', 'front'].flatMap((plane) =>
    layersOfPlane(ROAD, zoneScenes, plane).filter(({ layer, span, anchored, index, zone, cut }) => {
      const { share } = layerShare(layer, { mission: ROAD, index, zone, cameraX, cut });
      const onScreen = layerTiles(layer, span, cameraX, anchored).length > 0;

      return share > 0 && onScreen && !cutAway(cut, cameraX);
    }),
  );

describe('where one zone of Sambor Prei Kuk hands over to the next', () => {
  it.each(ROAD.zones.map((zone, index) => [zone.scene, index]))(
    'shows nothing of the zone before once inside the %s, but what stands on the cut',
    (_, index) => {
      const { left, right } = ROAD.zones[index];
      const cutBefore = zoneCut(ROAD, zoneScenes, index)?.from ?? -Infinity;
      const strays = [];
      for (let cameraX = left; cameraX <= right - VIEW; cameraX += 32) {
        const others = shownAt(cameraX).filter((each) => each.index < index);
        const allowed = cameraX < cutBefore + VIEW ? index - 1 : index;
        strays.push(
          ...others.filter((each) => each.index < allowed).map(({ layer }) => layer.name),
        );
      }

      expect([...new Set(strays)]).toEqual([]);
    },
  );

  it('never lets a layer reach into the zone after next', () => {
    const strays = ROAD.zones.flatMap(({ left }, index) =>
      shownAt(left).filter((each) => Math.abs(each.index - index) > 1),
    );

    expect(strays.map(({ layer }) => layer.name)).toEqual([]);
  });
});
