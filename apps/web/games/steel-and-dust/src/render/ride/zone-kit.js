import { scenePalette } from '../scene/scene-palette.js';
import { stretchShading } from '../tiles/tile-stretches.js';

function loadedKit(scene, index) {
  const kit = scene.backdrop.tiles?.kits[scene.mission.zones[index]?.tiles?.kit];

  return kit?.ready ? kit : null;
}

function shadeOf(scene) {
  const { shadow, rim, kitShades } = scenePalette(scene.theme).ground;

  return { color: shadow, rim, kits: kitShades };
}

function wallOf(kit, scene) {
  if (!kit?.block?.ready) {
    return null;
  }

  return {
    block: kit.block.image,
    cap: kit.cap?.ready ? kit.cap.image : null,
    shading: stretchShading(kit.shading, shadeOf(scene)),
  };
}

// a strip kit carries its ground on past the cut from its own strips (strip-seam.js)
function stripOf(kit, scene) {
  if (!kit?.shading?.strip) {
    return null;
  }

  return { kit, shade: shadeOf(scene), createCanvas: scene.backdrop.tiles.createCanvas };
}

export function zoneOnRide(scene, index, place) {
  const kit = loadedKit(scene, index);

  return {
    ...place,
    kit: kit?.image ?? null,
    wall: wallOf(kit, scene),
    strip: stripOf(kit, scene),
  };
}
