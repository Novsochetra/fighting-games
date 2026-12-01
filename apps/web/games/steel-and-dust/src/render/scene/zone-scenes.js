import { VIEW_WIDTH } from '../../config.js';
import { drawLights } from './scene-lights.js';

const DIRECTORY = 'assets/backdrops/';
// a layer lines up with the road where the screen's middle is, so the scenes of two zones meet
// at the road between them whatever their drift
const MIDDLE = VIEW_WIDTH / 2;

function loadImage({ createImage, baseUrl }, path) {
  const piece = { image: createImage(), ready: false, settled: false };
  piece.image.onload = () => Object.assign(piece, { ready: true, settled: true });
  piece.image.onerror = () => {
    piece.settled = true;
  };
  piece.image.src = `${baseUrl}${DIRECTORY}${path}`;

  return piece;
}

// the loaded image marks this same object ready, so the layer's own fields go onto it
function loadLayers(loaders, folder, layers = []) {
  return layers.map((layer) =>
    Object.assign(loadImage(loaders, `${folder}/${layer.name}.png`), layer),
  );
}

export function loadZoneScenes(loaders, spec) {
  if (!spec.scenes) {
    return null;
  }

  const scenes = Object.entries(spec.scenes).map(([name, scene]) => [
    name,
    {
      layers: loadLayers(loaders, spec.folder, scene.layers),
      fronts: loadLayers(loaders, spec.folder, scene.fronts),
    },
  ]);

  return {
    byName: Object.fromEntries(scenes),
    halo: loadImage(loaders, `${spec.folder}/glow-halo.png`),
  };
}

export function zoneScenePieces(zoneScenes) {
  if (!zoneScenes) {
    return [];
  }

  const scenes = Object.values(zoneScenes.byName);

  return [...scenes.flatMap((scene) => [...scene.layers, ...scene.fronts]), zoneScenes.halo];
}

export function sceneSpan(mission, index) {
  const zone = mission.zones[index];
  const before = mission.zones[index - 1];
  const after = mission.zones[index + 1];

  return {
    from: before ? (before.right + zone.left) / 2 : -VIEW_WIDTH,
    to: after ? (zone.right + after.left) / 2 : mission.length + VIEW_WIDTH,
  };
}

// whole copies of the layer side by side, as many as fit the span at its drift, so one never
// runs on into the next zone's
export function layerTiles(layer, span, cameraX) {
  const width = layer.image.width;
  const start = (span.from - cameraX) * layer.parallax + MIDDLE * (1 - layer.parallax);
  const count = Math.max(1, Math.floor(((span.to - span.from) * layer.parallax) / width));

  return Array.from({ length: count }, (_, i) => Math.round(start + i * width)).filter(
    (x) => x < VIEW_WIDTH && x + width > 0,
  );
}

function drawLayers(context, layers, { span, cameraX, tick, halo }) {
  for (const layer of layers) {
    if (layer.ready && layer.image.width > 0) {
      for (const x of layerTiles(layer, span, cameraX)) {
        context.drawImage(layer.image, x, 0);
        drawLights(context, { halo, lights: layer.lights, x, tick });
      }
    }
  }
}

export function drawZoneScenes(painter, setLayer, { game, backdrop, cameraX, mission }, plane) {
  const zoneScenes = backdrop.zoneScenes;
  if (!zoneScenes) {
    return;
  }

  setLayer(0, true);
  mission.zones.forEach((zone, index) => {
    const scene = zoneScenes.byName[zone.scene];
    if (scene) {
      const layers = plane === 'back' ? scene.layers : scene.fronts;
      const span = sceneSpan(mission, index);
      drawLayers(painter.context, layers, {
        span,
        cameraX,
        tick: game.tickCount,
        halo: zoneScenes.halo,
      });
    }
  });
}
