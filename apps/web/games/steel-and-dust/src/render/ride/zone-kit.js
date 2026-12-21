import { scenePalette } from '../scene/scene-palette.js';
import { stretchShading } from '../tiles/tile-stretches.js';

function loadedKit(scene, index) {
  const kit = scene.backdrop.tiles?.kits[scene.mission.zones[index]?.tiles?.kit];

  return kit?.ready ? kit : null;
}

function wallOf(kit, scene) {
  if (!kit?.block?.ready) {
    return null;
  }

  const { shadow, rim, kitShades } = scenePalette(scene.theme).ground;

  return {
    block: kit.block.image,
    cap: kit.cap?.ready ? kit.cap.image : null,
    shading: stretchShading(kit.shading, { color: shadow, rim, kits: kitShades }),
  };
}

export function zoneOnRide(scene, index, place) {
  const kit = loadedKit(scene, index);

  return { ...place, kit: kit?.image ?? null, wall: wallOf(kit, scene) };
}
