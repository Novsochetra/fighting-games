import { layersOfPlane } from '../../../../src/render/scene/zone-scenes.js';
import { fileOf } from './picture-data.js';

const PLANES = { back: 'behind', front: 'front' };

// a layer that moves against the road stands at no place on it
const isStill = ({ layer }) =>
  layer.parallax === 1 && layer.ready && !layer.sinkY && !layer.drift && !layer.rolls;

function boxesOf({ layer, span, anchored }) {
  const { width, height } = layer.image;
  const left = Math.round((anchored ?? span.from) + (layer.shiftX ?? 0));
  const count = layer.once ? 1 : Math.max(1, Math.floor((span.to - span.from) / width));

  return Array.from({ length: count }, (_, i) => ({
    x: left + i * width,
    y: layer.offsetY ?? 0,
    width,
    height,
  }));
}

export function layerThings({ mission, backdrop }) {
  if (!backdrop.zoneScenes) {
    return [];
  }

  return Object.entries(PLANES).flatMap(([plane, layer]) =>
    layersOfPlane(mission, backdrop.zoneScenes, plane)
      .filter(isStill)
      .flatMap((placed) =>
        boxesOf(placed).map((box, i) => ({
          id: `${placed.index}/${plane}/${placed.layer.name}/${i}`,
          name: placed.layer.name,
          file: fileOf(placed.layer.image),
          ...box,
          layer,
          stands: null,
        })),
      ),
  );
}
