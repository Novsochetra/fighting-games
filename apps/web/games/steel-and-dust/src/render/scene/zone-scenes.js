import { VIEW_WIDTH } from '../../config.js';
import { clamp } from '../../lib/math.js';
import { loadBackdropImage as loadImage } from './backdrop-image.js';
import { drawFlow, loadFlow } from './layer-flows.js';
import { drawLights } from './scene-lights.js';
import { drawZonePlates, zoneShare } from './zone-plates.js';

// a layer lines up with the road where the screen's middle is, so the scenes of two zones meet
// at the road between them whatever their drift
const MIDDLE = VIEW_WIDTH / 2;

// the loaded image marks this same object ready, so the layer's own fields go onto it, and the
// water that pours over it is loaded beside it
function loadLayers(loaders, folder, layers = []) {
  return layers.map((layer) =>
    Object.assign(loadImage(loaders, `${folder}/${layer.name}.png`), layer, {
      flow: layer.flow ? loadFlow(loaders, folder, layer.flow) : null,
    }),
  );
}

export function loadZoneScenes(loaders, spec) {
  if (!spec.scenes) {
    return null;
  }

  const scenes = Object.entries(spec.scenes).map(([name, scene]) => [
    name,
    {
      plate: scene.plate ? loadLayers(loaders, spec.folder, [scene.plate])[0] : null,
      layers: loadLayers(loaders, spec.folder, scene.layers),
      fronts: loadLayers(loaders, spec.folder, scene.fronts),
      ambient: scene.ambient ?? null,
      grade: scene.grade ?? null,
      afterBoss: scene.afterBoss ?? null,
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
  const layers = scenes.flatMap((scene) => [scene.plate, ...scene.layers, ...scene.fronts]);
  const flows = layers.map((layer) => layer?.flow).filter(Boolean);

  return [...layers.filter(Boolean), ...flows, zoneScenes.halo];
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
// runs on into the next zone's; a layer lines up with the road at the screen's middle, or, in a
// zone a ride reaches or for a layer that says so (`anchor: 'zone'`), with its left edge on the
// screen's left as the zone starts.
// `shiftX` moves a layer that far along from there
export function layerTiles(layer, span, cameraX, anchored = null) {
  const width = layer.image.width;
  const start =
    (anchored === null
      ? (span.from - cameraX) * layer.parallax + MIDDLE * (1 - layer.parallax)
      : (anchored - cameraX) * layer.parallax) + (layer.shiftX ?? 0);
  const count = Math.max(1, Math.floor(((span.to - span.from) * layer.parallax) / width));

  return Array.from({ length: count }, (_, i) => Math.round(start + i * width)).filter(
    (x) => x < VIEW_WIDTH && x + width > 0,
  );
}

// a layer that drifts on its own (`drift`, px a tick, + to the right: a sea of cloud) moves while
// the camera holds, each copy followed by the next so no gap opens
function driftedTiles(layer, tiles, tick) {
  if (!layer.drift) {
    return tiles;
  }

  const width = layer.image.width;
  const shift = (((tick * layer.drift) % width) + width) % width;

  return tiles.flatMap((x) => [Math.round(x + shift), Math.round(x + shift - width)]);
}

// a layer with `sinkY` sinks that many rows as the camera crosses its zone, as far ridges do
// while the heroes climb
function sinkOf(layer, zone, cameraX) {
  if (!layer.sinkY) {
    return 0;
  }

  const travel = Math.max(1, zone.right - VIEW_WIDTH - zone.left);

  return Math.round(layer.sinkY * clamp((cameraX - zone.left) / travel, 0, 1));
}

// a layer with `fade` shows as much as its zone's plate does, so a slow layer whose one copy is
// still on screen past its zone fades out with it
function drawLayer(
  context,
  { layer, span, zone, anchored, index },
  { cameraX, tick, halo, mission },
) {
  const share = layer.fade ? zoneShare(mission, index, cameraX) : 1;
  if (share <= 0) {
    return;
  }

  if (layer.fade) {
    context.globalAlpha = share;
  }

  // a canopy hanging into the view bobs a pixel in the wind (`bob`)
  const bob = layer.bob ? Math.round(layer.bob * Math.sin(tick / 55)) : 0;
  const offsetY = (layer.offsetY ?? 0) + sinkOf(layer, zone, cameraX) + bob;
  const lights = (layer.lights ?? []).map(([x, y]) => [x, y + offsetY]);
  for (const x of driftedTiles(layer, layerTiles(layer, span, cameraX, anchored), tick)) {
    context.drawImage(layer.image, x, offsetY);
    drawFlow(context, layer.flow, { x, y: offsetY, tick });
    drawLights(context, { halo, lights, x, tick });
  }

  if (layer.fade) {
    context.globalAlpha = 1;
  }
}

// every zone's layers of one plane, the farthest first: near where two zones meet, a slow layer
// of the next zone already shows, and it must stay behind this zone's nearer one
function layersOfPlane(mission, zoneScenes, plane) {
  const placed = mission.zones.flatMap((zone, index) => {
    const scene = zoneScenes.byName[zone.scene];
    if (!scene) {
      return [];
    }

    const layers = plane === 'back' ? scene.layers : scene.fronts;
    const reached = Boolean(mission.zones[index - 1]?.exit);

    return layers.map((layer) => ({
      layer,
      span: layer.inZone
        ? { ...sceneSpan(mission, index), to: zone.right }
        : sceneSpan(mission, index),
      zone,
      index,
      anchored: reached || layer.anchor === 'zone' ? zone.left : null,
    }));
  });

  return placed.sort((first, second) => first.layer.parallax - second.layer.parallax);
}

export function drawZoneScenes(painter, setLayer, { game, backdrop, cameraX, mission }, plane) {
  const zoneScenes = backdrop.zoneScenes;
  if (!zoneScenes) {
    return;
  }

  if (plane === 'back') {
    drawZonePlates(painter, setLayer, { mission, zoneScenes, cameraX });
  }

  setLayer(0, true);
  const look = { cameraX, tick: game.tickCount, halo: zoneScenes.halo, mission };
  for (const placed of layersOfPlane(mission, zoneScenes, plane)) {
    if (placed.layer.ready && placed.layer.image.width > 0) {
      drawLayer(painter.context, placed, look);
    }
  }
}
