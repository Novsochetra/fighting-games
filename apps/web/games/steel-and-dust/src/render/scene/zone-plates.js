import { VIEW_WIDTH } from '../../config.js';
import { clamp } from '../../lib/math.js';
import { cutLine, insideCut } from './zone-cut.js';
import { sceneSpan } from './zone-scenes.js';

// how far before the end of a zone's stretch the next zone's plate starts to show through
const FADE = VIEW_WIDTH / 2;

function cutAround(mission, zoneScenes, index) {
  const ahead = cutLine(mission, zoneScenes, index);
  if (ahead !== null) {
    return { left: index, x: ahead };
  }

  const behind = cutLine(mission, zoneScenes, index - 1);

  return behind === null ? null : { left: index - 1, x: behind };
}

function drawCutPair(context, { mission, zoneScenes, spans, cameraX, cut }) {
  const sides = [
    { index: cut.left, from: -Infinity, to: cut.x },
    { index: cut.left + 1, from: cut.x, to: Infinity },
  ];
  for (const { index, from, to } of sides) {
    const plate = zonePlate(zoneScenes, mission.zones[index]);
    insideCut(context, { cut: { from, to }, cameraX }, () =>
      drawPlate(context, plate, { span: spans[index], cameraX }),
    );
  }
}

// a zone's far plate (`plate` in its scene) fills the screen behind its layers, its left edge on
// the screen's left as its stretch starts, drifting at its own `parallax`, `offsetY` rows down
export function drawPlate(context, plate, { span, cameraX, alpha = 1 }) {
  if (!plate?.ready || plate.image.width <= 0 || alpha <= 0) {
    return;
  }

  context.globalAlpha = alpha;
  context.drawImage(
    plate.image,
    Math.round((span.from - cameraX) * plate.parallax),
    plate.offsetY ?? 0,
  );
  context.globalAlpha = 1;
}

export const zonePlate = (zoneScenes, zone) => zoneScenes?.byName[zone?.scene]?.plate ?? null;

// the plate of the zone the middle of the screen is in; walking on along the road, the next
// zone's fades in over the last of the stretch, so the far scenery changes without a seam
export function drawZonePlates(painter, setLayer, { mission, zoneScenes, cameraX }) {
  const middle = cameraX + VIEW_WIDTH / 2;
  const count = mission.zones.length;
  const spans = mission.zones.map((_, index) => sceneSpan(mission, index));
  const found = spans.findIndex((span) => middle < span.to);
  const index = found < 0 ? count - 1 : found;
  const cut = cutAround(mission, zoneScenes, index);
  if (cut) {
    setLayer(0, false);
    drawCutPair(painter.context, { mission, zoneScenes, spans, cameraX, cut });

    return;
  }

  const plate = zonePlate(zoneScenes, mission.zones[index]);
  if (!plate) {
    return;
  }

  setLayer(0, false);
  drawPlate(painter.context, plate, { span: spans[index], cameraX });

  if (index + 1 < count) {
    const alpha = clamp((middle - (spans[index].to - FADE)) / FADE, 0, 1);
    const next = zonePlate(zoneScenes, mission.zones[index + 1]);
    drawPlate(painter.context, next, { span: spans[index + 1], cameraX, alpha });
  }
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
