import { layerTiles, layersOfPlane, sinkOf } from '../../../../src/render/scene/zone-scenes.js';
import { KINDS } from './object-kinds.js';

// a layer's glass, mist and shade are seen through, so only its solid paint takes a click
const SOLID_PAINT = 200;

// the painted layers of each zone's scene, picked as one picture each: they are drawn in the
// screen's own columns at their drift, so where one stands depends on the camera, and the things
// are found again as it moves. The back layers lie under everything, the fronts over everything
const LAYERS = { back: -1, front: 9 };
const PLANES = { back: 'layers', front: 'fronts' };

function refOf(doc, { scenes, placed, plane }) {
  const sceneName = placed.zone.scene;
  const index = scenes.byName[sceneName][PLANES[plane]].indexOf(placed.layer);

  return { doc, list: 'layers', at: ['scenes', sceneName, PLANES[plane], index] };
}

function tilesOf(placed, cameraX) {
  const { layer, span, anchored, zone } = placed;
  const top = (layer.offsetY ?? 0) + sinkOf(layer, zone, { cameraX, rideShare: 0 });

  return layerTiles(layer, span, cameraX, anchored).map((x) => ({
    left: Math.round(cameraX) + x,
    top,
    width: layer.image.width,
    height: layer.image.height,
  }));
}

function planeThings({ theme, spec, scenes, mission, cameraX }, plane) {
  return layersOfPlane(mission, scenes, plane)
    .filter((placed) => placed.layer.ready && placed.layer.image.width > 0)
    .flatMap((placed) => {
      const ref = refOf(theme, { scenes, placed, plane });
      const entry = spec.scenes?.[ref.at[1]]?.[ref.at[2]]?.[ref.at[3]];
      if (!entry) {
        return [];
      }

      return tilesOf(placed, cameraX).map((box) => ({
        key: `${theme}/${ref.at.join('/')}`,
        ref,
        entry,
        name: KINDS.layers.name(entry),
        box,
        mask: { image: placed.layer.image, sx: 0, sy: 0, solid: SOLID_PAINT },
        layer: LAYERS[plane],
      }));
    });
}

export function layerObjects({ theme, spec, view, mission, cameraX }) {
  const scenes = view?.backdrops[theme]?.zoneScenes;
  if (!scenes || !spec) {
    return [];
  }

  const look = { theme, spec, scenes, mission, cameraX };

  return [...planeThings(look, 'back'), ...planeThings(look, 'front')];
}
