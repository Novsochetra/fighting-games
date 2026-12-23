import { VIEW_WIDTH } from '../../config.js';
import { clamp } from '../../lib/math.js';
import { rideProgress } from '../../sim/stage/ride-motion.js';
import { daybreakOf, daybreakShare, thinnedBy } from './daybreak.js';
import { drawFlow } from './layer-flows.js';
import { floodShift } from './layer-float.js';
import { laidWith, layerStrength } from './layer-laying.js';
import { drawLayerPicture } from './layer-warp.js';
import { drawLights } from './scene-lights.js';
import { layerShare } from './layer-share.js';
import { turnShare } from './boss-turn.js';
import { drawZonePlates } from './zone-plates.js';
import { insideCut, zoneCut } from './zone-cut.js';

// a layer lines up with the road where the screen's middle is, so the scenes of two zones meet
// at the road between them whatever their drift
const MIDDLE = VIEW_WIDTH / 2;

export { loadZoneScenes, zoneScenePieces } from './zone-scenes-load.js';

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
  const count = layer.once
    ? 1
    : Math.max(1, Math.floor(((span.to - span.from) * layer.parallax) / width));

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

function drawLayer(context, placed, look) {
  const { cameraX, tick, halo, mission } = look;
  const { layer, span, zone, anchored, index } = placed;
  const { share, veiled } = layerShare(layer, { mission, index, zone, cameraX, cut: placed.cut });
  if (share <= 0) {
    return;
  }

  const alpha = share * thinnedOnLook(layer, zone, look) * layerStrength(layer, look.game);

  // a canopy hanging into the view bobs a pixel in the wind (`bob`)
  const bob = layer.bob ? Math.round(layer.bob * Math.sin(tick / 55)) : 0;
  const carried = sinkOf(layer, zone, look) + floodShift(layer, look.game, cameraX);
  const offsetY = (layer.offsetY ?? 0) + carried + bob;
  const lights = (layer.lights ?? []).map(([x, y]) => [x, y + offsetY]);
  laidWith(context, { alpha, veiled, blend: layer.blend }, () => {
    for (const x of driftedTiles(layer, layerTiles(layer, span, cameraX, anchored), tick)) {
      drawLayerPicture(context, layer, { x, y: offsetY, tick, turn: look.turn });
      drawFlow(context, layer.flow, { x, y: offsetY, tick, cameraX: cameraX - zone.left });
      drawLights(context, { halo, lights, x, tick });
    }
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
      // what stands on the cut itself (`uncut`, the trees the cut hides behind) is never cut
      cut: layer.uncut ? null : zoneCut(mission, zoneScenes, index),
    }));
  });

  // a layer may be drawn over the nearer ones it lies on (`order`: a reflection on the water)
  const depth = ({ layer }) => layer.order ?? layer.parallax;

  return placed.sort((first, second) => depth(first) - depth(second));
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

// under a ride's open sky a layer that stands near the road (`ride: false`: water, a wall, the
// next tiers) is left out of the still sky, as the road it stands on scrolls away under the heroes;
// the zone ahead's band brings its own down with it (`riding: 'grounded'`), only those
// and as the ride ends its near fronts come into place: the grass at its foot (`riding: 'near'`)
// from below, the leaves over it (`'overhead'`) from above; a zone left can sink away with only
// what stands in it (`'standing'`), as roots cut to hang off the screen's top would show the cut
const isNear = (layer) => (layer.parallax ?? 1) > 1;
const isOverhead = (layer) => (layer.offsetY ?? 0) < 0;

const RIDE_SHOWS = {
  grounded: (layer) => layer.ride === false,
  near: (layer) => isNear(layer) && !isOverhead(layer),
  overhead: (layer) => isNear(layer) && isOverhead(layer),
  standing: (layer) => isNear(layer) && !layer.hang,
};

const shownOnRide = ({ layer }, riding) =>
  RIDE_SHOWS[riding]?.(layer) ?? (!riding || layer.ride !== false);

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
}

export function drawZoneScenes(painter, setLayer, scene, plane) {
  const { game, backdrop, cameraX, mission, riding = false } = scene;
  const zoneScenes = backdrop.zoneScenes;
  if (!zoneScenes) {
    return;
  }

  if (plane === 'back' && !RIDE_SHOWS[riding]) {
    drawZonePlates(painter, setLayer, { mission, zoneScenes, cameraX, game });
  }

  setLayer(0, true);
  const rideShare = riding === true && game.stage?.exit ? rideProgress(game.stage.exit) : 0;
  const halo = zoneScenes.halo;
  const [tick, turn] = [game.tickCount, turnShare(game)];
  const look = { cameraX, tick, turn, halo, mission, rideShare, game, zoneScenes };
  const layers = layersOfPlane(mission, zoneScenes, plane);
  for (const placed of layers.filter((each) => shownOnRide(each, riding))) {
    drawPlaced(painter.context, placed, look);
  }
}
