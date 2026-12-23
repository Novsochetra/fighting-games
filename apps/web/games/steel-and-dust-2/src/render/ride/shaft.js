import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { clamp } from '../../lib/math.js';
import { isDrawable } from './ride-art.js';
import { driftLefts, flightOf, layerPicture } from './shaft-life.js';
import { drawPlate, zonePlate } from '../scene/zone-plates.js';
import { drawLights } from '../scene/scene-lights.js';
import { sceneSpan } from '../scene/zone-scenes.js';

// a shaft layer is a tall picture standing `from` pixels past the edge of the zone left (above it
// on a lift, below it in a fall), scrolled at its own `parallax` share of the ride; `repeat`
// stacks copies of it on through the shaft, `x` and `width` lay it across part of the screen
function layerTops(layer, { image, scroll, direction, shaftHeight }) {
  const moved = Math.round(scroll * (layer.parallax ?? 1));
  const from = layer.from ?? 0;
  const span = layer.repeat ? Math.max(image.height, shaftHeight - from) : image.height;
  const count = Math.ceil(span / image.height);

  return Array.from({ length: count }, (_, i) => {
    const near = from + i * image.height;

    return direction > 0 ? moved - near - image.height : VIEW_HEIGHT - moved + near;
  }).filter((top) => top < VIEW_HEIGHT && top + image.height > 0);
}

export function layerTopOf(art, layout, name) {
  const layer = art?.shaft.layers.find((each) => each.name === name);
  if (!layer || !isDrawable(layer.picture)) {
    return null;
  }

  const moved = Math.round(layout.scroll * (layer.parallax ?? 1));
  const { height } = layer.picture.image;
  const near = layer.from ?? 0;

  return layout.direction > 0 ? moved - near - height : VIEW_HEIGHT - moved + near;
}

// a layer that keeps with the deck (`drifts`, 1 for all the way, less for one further back) goes
// across the screen as the deck does on a ride that lands elsewhere on it than it set off from
function layerLefts(layer, image, { tick = 0, aside = 0 }) {
  if (layer.drift) {
    return driftLefts(layer, image, tick);
  }

  const x = (layer.x ?? 0) + Math.round(aside * (layer.drifts ?? 0));
  const width = layer.width ?? image.width;
  const count = Math.max(1, Math.ceil(width / image.width));

  return Array.from({ length: count }, (_, i) => x + i * image.width).filter(
    (left) => left < VIEW_WIDTH,
  );
}

// a layer with `fade` ([in from, in to, out from, out to], shares of the ride) comes in and goes
// out again over the ride, so it is not on screen as the ride starts or ends; one that is nothing but
// light says how it is laid on (`blend`)
function fadeOf(layer, progress) {
  if (!layer.fade) {
    return 1;
  }

  const [inFrom, inTo, outFrom, outTo] = layer.fade;
  const coming = clamp((progress - inFrom) / Math.max(inTo - inFrom, 1e-6), 0, 1);
  const going = clamp((outTo - progress) / Math.max(outTo - outFrom, 1e-6), 0, 1);

  return Math.min(coming, going);
}

// a layer may end after its first `rows` (Koh Rong's shaft rock and the rock behind it, ending
// under the grotto's top), so neither shows under the grotto's lip
function drawPiece(context, { image, rows, x, y }) {
  if (!rows) {
    context.drawImage(image, x, y);

    return;
  }

  const height = Math.min(rows, image.height);
  context.drawImage(image, 0, 0, image.width, height, x, y, image.width, height);
}

function drawLayer(context, { layer, layout }) {
  const alpha = fadeOf(layer, layout.progress);
  if (alpha <= 0) {
    return;
  }

  const { image } = layer.picture;
  if (layer.fade) {
    context.globalAlpha = alpha;
  }

  if (layer.blend) {
    context.globalCompositeOperation = layer.blend;
  }

  for (const top of layerTops(layer, { image, ...layout })) {
    const flight = flightOf(layer, { top, direction: layout.direction });
    const piece = layerPicture(layer, { tick: layout.tick ?? 0, flying: flight.flying });
    const y = top + flight.y;
    const lights = (layer.lights ?? []).map(([lightX, lightY]) => [lightX, lightY + y]);

    layerLefts(layer, image, layout).forEach((left) => {
      drawPiece(context, { image: piece.image, rows: layer.rows, x: left + flight.x, y });
      drawLights(context, {
        halo: layout.halo,
        lights,
        x: left + flight.x,
        tick: layout.tick ?? 0,
      });
    });
  }

  if (layer.blend) {
    context.globalCompositeOperation = 'source-over';
  }

  if (layer.fade) {
    context.globalAlpha = 1;
  }
}

// the shaft's far plane may end at the walk line of the zone ahead (`below`, a row of the screen),
// so none of it stands in that zone's sky
function clipBelow(context, below) {
  context.beginPath();
  context.rect(0, below, VIEW_WIDTH, Math.max(0, VIEW_HEIGHT - below));
  context.clip();
}

// behind the zones, in front of the riders (`front`), or over the zones and behind the riders
// (`join`), where it hides the line a zone's picture ends on
const planeOf = ({ front, join }) => {
  if (front) {
    return 'front';
  }

  return join ? 'join' : 'back';
};

function drawLayers(context, { art, layout, plane }) {
  for (const layer of art?.shaft.layers ?? []) {
    if (planeOf(layer) === plane && isDrawable(layer.picture)) {
      drawLayer(context, { layer, layout });
    }
  }
}

export function drawShaft(painter, { art, layout, plane, below = null }) {
  const { context } = painter;
  if (below === null) {
    drawLayers(context, { art, layout, plane });

    return;
  }

  context.save();
  clipBelow(context, below);
  drawLayers(context, { art, layout, plane });
  context.restore();
}

// the far plates behind the shaft, the one of the zone left fading into the one of the zone ahead:
// the ride's own (`plates`), or else the two zones' own plates where their cameras left them
export function drawPlates(painter, { art, progress, scene, ride }) {
  const { context } = painter;
  const [from, to] = art?.shaft.plates ?? [];
  if (from || to) {
    const span = { from: 0 };
    drawPlate(context, from && { ...from, parallax: 0 }, { span, cameraX: 0 });
    drawPlate(context, to && { ...to, parallax: 0 }, { span, cameraX: 0, alpha: progress });

    return;
  }

  const { mission, backdrop, game } = scene;
  const index = game.stage.zoneIndex;
  const zoneScenes = backdrop.zoneScenes;
  const left = { span: sceneSpan(mission, index), cameraX: ride.from.cameraX };
  const ahead = { span: sceneSpan(mission, index + 1), cameraX: ride.to.cameraX, alpha: progress };
  drawPlate(context, zonePlate(zoneScenes, mission.zones[index]), left);
  drawPlate(context, zonePlate(zoneScenes, mission.zones[index + 1]), ahead);
}
