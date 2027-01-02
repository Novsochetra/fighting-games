import { VIEW_WIDTH } from '../../config.js';
import { bobOf } from '../../data/bob.js';
import { clamp } from '../../lib/math.js';
import { rideProgress } from '../../sim/stage/ride-motion.js';
import { daybreakOf, daybreakShare, thinnedBy } from './daybreak.js';
import { drawEclipseSky } from './eclipse/draw-eclipse-sky.js';
import { drawAirBehind } from './layer-air.js';
import { drawAmong } from './layer-among.js';
import { byDepth, drawInDepth } from './layer-depth.js';
import { drawFlow } from './layer-flows.js';
import { floodShift } from './layer-float.js';
import { laidWith, layerStrength } from './layer-laying.js';
import { drawRuns, passedBy } from './layer-loops.js';
import { layerTiles, placedTiles } from './layer-tiles.js';
import { isBandOnly, shownOnRide } from './ride-layers.js';
import { drawLayerTones } from './robbed-light.js';
import { drawLights } from './scene-lights.js';
import { scenePalette } from './scene-palette.js';
import { layerShare } from './layer-share.js';
import { turnShare } from './boss-turn.js';
import { drawZonePlates } from './zone-plates.js';
import { insideCut, layerCut } from './zone-cut.js';

export { layerTiles };
export { loadZoneScenes, zoneScenePieces } from './zone-scenes-load.js';

// the scenery of two zones meets half way along the road between them, or where the second says so
const borderOf = (before, after) => after.sceneFrom ?? (before.right + after.left) / 2;

export function sceneSpan(mission, index) {
  const zone = mission.zones[index];
  const before = mission.zones[index - 1];
  const after = mission.zones[index + 1];

  return {
    from: before ? borderOf(before, zone) : -VIEW_WIDTH,
    to: after ? borderOf(zone, after) : mission.length + VIEW_WIDTH,
  };
}

// a layer with `sinkY` sinks that many rows as the camera crosses its zone, as far ridges do
// while the heroes climb
export function sinkOf(layer, zone, { cameraX, rideShare }) {
  // and one in the sky a ride leaves behind under open sky (`rideSinkY`, Koh Rong's bay under the
  // hoist) keeps sinking as the heroes rise, not frozen while the cliff goes by
  const riding = Math.round((layer.rideSinkY ?? 0) * rideShare);
  if (!layer.sinkY) {
    return riding;
  }

  const travel = Math.max(1, zone.right - VIEW_WIDTH - zone.left);

  return riding + Math.round(layer.sinkY * clamp((cameraX - zone.left) / travel, 0, 1));
}

// a layer may be shown only while the road is so (`shown`: the Gallop's island as it nears)
const isShown = ({ shown }, game) => shown?.(game) !== false;

function drawTiles(context, { layer, zone }, { look, tiles, offsetY }) {
  const { cameraX, tick, halo, turn, game } = look;
  const lights = (layer.lights ?? []).map(([x, y]) => [x, y + offsetY]);
  const passed = passedBy(layer, game);
  for (const tile of tiles) {
    drawRuns(context, { layer, x: tile, passed }, (x) => {
      drawLayerTones(context, layer, { x, y: offsetY, tick, turn, game });
      drawFlow(context, layer.flow, { x, y: offsetY, tick, cameraX: cameraX - zone.left });
      drawLights(context, { halo, lights, x, tick });
    });
  }
}

function drawLayer(context, placed, look) {
  drawAirBehind(context, placed, look);

  const { cameraX, tick, mission } = look;
  const { layer, zone, index } = placed;
  const { share, veiled } = layerShare(layer, { mission, index, zone, cameraX, cut: placed.cut });
  if (share <= 0 || !isShown(layer, look.game)) {
    return;
  }

  const alpha = share * thinnedOnLook(layer, zone, look) * layerStrength(layer, look.game);

  // a canopy hanging into the view bobs a pixel in the wind (`bob`), and a raft on the water, each
  // at a time of its own (`bobAt`)
  const bob = layer.bob ? bobOf(layer, look.game?.bobTick ?? tick) : 0;
  const carried = sinkOf(layer, zone, look) + floodShift(layer, look.game, cameraX);
  const offsetY = (layer.offsetY ?? 0) + carried + bob;
  const tiles = placedTiles(placed, look);
  laidWith(context, { alpha, veiled, blend: layer.blend }, () => {
    drawTiles(context, placed, { look, tiles, offsetY });
  });
}

function thinnedOnLook(layer, zone, look) {
  const daybreak = daybreakOf(look.zoneScenes, zone);

  return daybreak ? thinnedBy(daybreak, layer, daybreakShare(look.game, daybreak)) : 1;
}

function placedLayers(mission, zoneScenes, plane) {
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
      cut: layerCut(layer, { mission, zoneScenes, index }),
    }));
  });

  return placed.sort(byDepth);
}

// a road's layers never change places while it is played, and every frame asks for them
const placedOn = new WeakMap();

// every zone's layers of one plane, the farthest first: near where two zones meet, a slow layer
// of the next zone already shows, and it must stay behind this zone's nearer one
export function layersOfPlane(mission, zoneScenes, plane) {
  const known = placedOn.get(mission);
  const planes = known?.zoneScenes === zoneScenes ? known.planes : {};
  planes[plane] ??= placedLayers(mission, zoneScenes, plane);
  placedOn.set(mission, { zoneScenes, planes });

  return planes[plane];
}

function drawPlaced(context, placed, look) {
  if (!placed.layer.ready || placed.layer.image.width <= 0) {
    return;
  }

  if (placed.cut) {
    insideCut(context, { cut: placed.cut, cameraX: look.cameraX }, (target) =>
      drawLayer(target, placed, look),
    );
  } else {
    drawLayer(context, placed, look);
  }

  drawAmong(context, placed, look);
}

const airColorsOf = ({ theme }) => (theme ? scenePalette(theme).ambient : null);

export function drawZoneScenes(painter, setLayer, scene, plane) {
  const { game, backdrop, cameraX, mission, riding = false } = scene;
  const zoneScenes = backdrop.zoneScenes;
  if (!zoneScenes) {
    return;
  }

  if (plane === 'back' && !isBandOnly(riding)) {
    drawZonePlates(painter, setLayer, { mission, zoneScenes, cameraX, game });
    drawEclipseSky(painter, setLayer, scene);
  }

  setLayer(0, true);
  const rideShare = riding === true && game.stage?.exit ? rideProgress(game.stage.exit) : 0;
  const halo = zoneScenes.halo;
  const [tick, turn] = [game.tickCount, turnShare(game)];
  const colors = airColorsOf(scene);
  const look = { cameraX, tick, turn, halo, mission, rideShare, game, zoneScenes, colors };
  const ride = { riding, hung: scene.hung };
  const shown = layersOfPlane(mission, zoneScenes, plane).filter((each) => shownOnRide(each, ride));
  const draw = (placed) => drawPlaced(painter.context, placed, look);
  drawInDepth(shown, { among: scene.among, draw });
}
