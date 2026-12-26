import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { clamp } from '../../lib/math.js';
import { cutBlend, cutLine, endsOnItsOwn, insideCut } from './zone-cut.js';
import { daybreakOf, daybreakShare } from './daybreak.js';
import { tonesOf } from './robbed-light.js';
import { sceneSpan } from './zone-scenes.js';

// how far before the end of a zone's stretch the next zone's plate starts to show through
const FADE = VIEW_WIDTH / 2;

// cut at its farther line, a zone's own sky would run on past the nearer one, while that is on the screen
function cutAround(mission, zoneScenes, index, middle) {
  const cuts = [index, index - 1]
    .map((left) => ({
      left,
      x: cutLine(mission, zoneScenes, left),
      blend: cutBlend(mission, zoneScenes, left),
    }))
    .filter(({ x }) => x !== null);
  const [first, second] = cuts;

  return second && Math.abs(second.x - middle) < Math.abs(first.x - middle) ? second : first;
}

// the plate left runs on whole under the soft edge and the next one fades in over it, so the two
// cross-fade with nothing from behind showing through; with a soft cut each plate also fills the
// screen's left edge, which its drift leaves open before its stretch starts (Koh Rong's village)
function drawCutPair(context, { mission, zoneScenes, spans, cameraX, cut, game }) {
  const sides = [
    { index: cut.left, from: -Infinity, to: cut.x + (cut.blend ?? 0) / 2 },
    { index: cut.left + 1, from: cut.x, to: Infinity, blendFrom: cut.blend },
  ];
  const fillLeft = Boolean(cut.blend);
  for (const { index, ...edges } of sides) {
    const zone = mission.zones[index];
    const where = { span: spans[index], cameraX, fillLeft };
    insideCut(context, { cut: edges, cameraX }, (target) => {
      drawPlateNow(target, { zoneScenes, zone, game }, where);
    });
  }
}

export const plateLeft = (plate, { span, cameraX }) =>
  Math.round((span.from - cameraX) * plate.parallax) + (plate.shiftX ?? 0);

// a zone's far plate (`plate` in its scene) fills the screen behind its layers, its left edge on
// the screen's left as its stretch starts (or `shiftX` along), drifting at its own `parallax`,
// `offsetY` rows down
export function drawPlate(context, plate, { span, cameraX, alpha = 1, fillLeft = false }) {
  if (!plate?.ready || plate.image.width <= 0 || alpha <= 0) {
    return;
  }

  context.globalAlpha = alpha;
  const x = plateLeft(plate, { span, cameraX });
  context.drawImage(plate.image, x, plate.offsetY ?? 0);
  drawPlateTop(context, plate, x);
  if (fillLeft && x > 0) {
    drawPlateLeft(context, plate, x);
  }

  context.globalAlpha = 1;
}

// a plate whose left edge stands in from the screen's left (`fillLeft`) has its first columns
// turned over into the gap, its mirrored top rows with them, so its own sky reaches the edge
function drawPlateLeft(context, plate, x) {
  context.save();
  context.beginPath();
  context.rect(0, 0, x, VIEW_HEIGHT);
  context.clip();
  context.translate(2 * x, 0);
  context.scale(-1, 1);
  context.drawImage(plate.image, x, plate.offsetY ?? 0);
  drawPlateTop(context, plate, x);
  context.restore();
}

// a plate set down from the screen's top (`offsetY` over 0) has its top rows mirrored above it,
// so its sky goes on to the screen's edge, never the road's own sky showing over it as a band
function drawPlateTop(context, plate, x) {
  const rows = plate.offsetY ?? 0;
  if (rows <= 0) {
    return;
  }

  const { width } = plate.image;
  context.save();
  context.translate(0, rows);
  context.scale(1, -1);
  context.drawImage(plate.image, 0, 0, width, rows, x, 0, width, rows);
  context.restore();
}

function drawPlateNow(context, { zoneScenes, zone, game }, where) {
  for (const { piece, alpha } of tonesOf(zonePlate(zoneScenes, zone), game)) {
    drawPlate(context, piece, { ...where, alpha });
  }

  drawDaybreakPlate(context, { zoneScenes, zone, game }, where);
}

function drawDaybreakPlate(context, { zoneScenes, zone, game }, where) {
  const daybreak = daybreakOf(zoneScenes, zone);
  const alpha = daybreakShare(game, daybreak);
  if (alpha > 0) {
    drawPlate(context, daybreak.plate, { ...where, alpha });
  }
}

export const zonePlate = (zoneScenes, zone) => zoneScenes?.byName[zone?.scene]?.plate ?? null;

function drawNextPlate(context, { mission, zoneScenes, spans, index, cameraX }) {
  const next = zonePlate(zoneScenes, mission.zones[index + 1]);
  if (!next) {
    return;
  }

  const middle = cameraX + VIEW_WIDTH / 2;
  const alpha = clamp((middle - (spans[index].to - FADE)) / FADE, 0, 1);
  drawPlate(context, next, { span: spans[index + 1], cameraX, alpha });
}

// the plate of the zone the middle of the screen is in; walking on along the road, the next
// zone's fades in over the last of the stretch, so the far scenery changes without a seam
export function drawZonePlates(painter, setLayer, { mission, zoneScenes, cameraX, game }) {
  const middle = cameraX + VIEW_WIDTH / 2;
  const count = mission.zones.length;
  const spans = mission.zones.map((_, index) => sceneSpan(mission, index));
  const found = spans.findIndex((span) => middle < span.to);
  const index = found < 0 ? count - 1 : found;
  const cut = cutAround(mission, zoneScenes, index, middle);
  if (cut) {
    setLayer(0, false);
    drawCutPair(painter.context, { mission, zoneScenes, spans, cameraX, cut, game });
    // past the line, a zone that ends on its own gives way to the next as one with no cut does
    if (cut.left < index && endsOnItsOwn(mission, zoneScenes, index)) {
      drawNextPlate(painter.context, { mission, zoneScenes, spans, index, cameraX });
    }

    return;
  }

  const plate = zonePlate(zoneScenes, mission.zones[index]);
  if (!plate) {
    return;
  }

  setLayer(0, false);
  const where = { span: spans[index], cameraX };
  drawPlateNow(painter.context, { zoneScenes, zone: mission.zones[index], game }, where);

  drawNextPlate(painter.context, { mission, zoneScenes, spans, index, cameraX });
}

// how much of a zone's own scenery shows with the screen's middle at `cameraX`, as its plate does:
// fading in over the last half screen before its stretch, all of it inside, fading out over the
// last half screen of its stretch as the next zone's fades in
export function zoneShare(mission, index, cameraX) {
  const middle = cameraX + VIEW_WIDTH / 2;
  const span = sceneSpan(mission, index);
  if (middle < span.from) {
    return mission.zones[index - 1] ? clamp((middle - (span.from - FADE)) / FADE, 0, 1) : 1;
  }

  if (middle < span.to) {
    return mission.zones[index + 1] ? 1 - clamp((middle - (span.to - FADE)) / FADE, 0, 1) : 1;
  }

  return 0;
}
