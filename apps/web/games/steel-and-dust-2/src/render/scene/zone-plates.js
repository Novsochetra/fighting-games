import { VIEW_WIDTH } from '../../config.js';
import { clamp, shareOver } from '../../lib/math.js';
import { cutBlend, cutLine, endsOnItsOwn, insideCut } from './zone-cut.js';
import { daybreakOf, daybreakShare } from './daybreak.js';
import { drawFirstLight } from './first-light.js';
import { drawPlate } from './plate-picture.js';
import { tonesOf } from './robbed-light.js';
import { drawSkyLift } from './sky-lift.js';
import { sceneSpan } from './zone-scenes.js';

// how far before the end of a zone's stretch the next zone's plate starts to show through
const FADE = VIEW_WIDTH / 2;

function cutOf(mission, zoneScenes, left) {
  const x = cutLine(mission, zoneScenes, left);
  const { cutGrain, skyTurn = null } = zoneScenes?.byName[mission.zones[left]?.scene] ?? {};
  const blend = cutBlend(mission, zoneScenes, left);

  return { left, x, blend, grain: Boolean(cutGrain), skyTurn };
}

// cut at its farther line, a zone's own sky would run on past the nearer one, while that is on the screen
function cutAround(mission, zoneScenes, index, middle) {
  const cuts = [index, index - 1]
    .map((left) => cutOf(mission, zoneScenes, left))
    .filter(({ x }) => x !== null);
  const [first, second] = cuts;

  return second && Math.abs(second.x - middle) < Math.abs(first.x - middle) ? second : first;
}

// the plate left runs on whole under the soft edge and the next one fades in over it, so the two
// cross-fade with nothing from behind showing through; with a soft cut each plate also fills the
// screen's left edge, which its drift leaves open before its stretch starts (Koh Rong's village)
function drawCutPair(context, { mission, zoneScenes, spans, cameraX, cut, game }) {
  if (cut.skyTurn) {
    drawTurningPair(context, { mission, zoneScenes, spans, cameraX, cut });

    return;
  }

  const sides = [
    { index: cut.left, from: -Infinity, to: cut.x + (cut.blend ?? 0) / 2 },
    { index: cut.left + 1, from: cut.x, to: Infinity, blendFrom: cut.blend, grain: cut.grain },
  ];
  const fillLeft = Boolean(cut.blend);
  for (const { index, ...edges } of sides) {
    const zone = mission.zones[index];
    const where = { span: spans[index], cameraX, fillLeft, tick: game?.tickCount };
    insideCut(context, { cut: edges, cameraX }, (target) => {
      drawPlateTones(target, { zoneScenes, zone, game }, where);
      drawLaterPlates(target, { zoneScenes, zone }, where);
      drawDaybreakPlate(target, { zoneScenes, zone, game, theme: mission.theme }, where);
    });
  }
}

// two skies of one shape, only the hour another (`skyTurn`: from and to, the camera's offset into the first zone), turn
// into one another over the whole screen: a line between them has nothing in an open sky to stand behind
function drawTurningPair(context, { mission, zoneScenes, spans, cameraX, cut }) {
  const [before, after] = [mission.zones[cut.left], mission.zones[cut.left + 1]];
  const [first, next] = [cut.left, cut.left + 1].map((index) => ({
    span: spans[index],
    cameraX,
    fillLeft: true,
  }));
  const turned = shareOver(cut.skyTurn, cameraX - before.left);
  if (turned < 1) {
    drawPlate(context, zonePlate(zoneScenes, before), first);
    drawLaterPlates(context, { zoneScenes, zone: before }, first);
  }

  drawPlate(context, zonePlate(zoneScenes, after), { ...next, alpha: turned });
  if (turned === 1) {
    drawLaterPlates(context, { zoneScenes, zone: after }, next);
  }
}

// the zone's plate, in the tones the light of the place has now
function drawPlateTones(context, { zoneScenes, zone, game }, where) {
  const storm = 1 - daybreakShare(game, daybreakOf(zoneScenes, zone));
  for (const { piece, alpha } of tonesOf(zonePlate(zoneScenes, zone), game)) {
    drawPlate(context, piece, { ...where, alpha });
    drawSkyLift(context, piece, { ...where, alpha: alpha * storm, tick: game?.tickCount });
  }
}

function drawDaybreakPlate(context, { zoneScenes, zone, game, theme }, where) {
  const daybreak = daybreakOf(zoneScenes, zone);
  const alpha = daybreakShare(game, daybreak);
  if (alpha > 0) {
    const plate = zonePlate(zoneScenes, zone);
    drawPlate(context, daybreak.plate, { ...where, alpha });
    drawFirstLight(context, { daybreak, plate, theme, share: alpha, where });
  }
}

// a zone long enough for the light to change in it has more plates (`later`), each from a column of the road on (`at`, an
// offset from its left wall), coming in over `blend` columns pixel by pixel, or over the whole sky as the camera goes
// (`turn`); it hangs just where the first one does
function drawLaterPlates(context, { zoneScenes, zone }, where) {
  for (const later of zoneScenes?.byName[zone?.scene]?.later ?? []) {
    if (later.turn) {
      drawPlate(context, later, {
        ...where,
        alpha: shareOver(later.turn, where.cameraX - zone.left),
      });
      continue;
    }

    const cut = { from: zone.left + later.at, to: Infinity, blendFrom: later.blend, grain: true };
    insideCut(context, { cut, cameraX: where.cameraX }, (target) =>
      drawPlate(target, later, { ...where, alpha: 1 }),
    );
  }
}

// the next zone's plate comes in over the last half screen of the stretch, or between two places of its
// own (`turnAt`, the middle of the screen from the zone's left wall): the weather turns on the way
const turnOf = ({ turnAt }, { zone, span, middle }) =>
  shareOver(turnAt ? turnAt.map((at) => zone.left + at) : [span.to - FADE, span.to], middle);

export const zonePlate = (zoneScenes, zone) => zoneScenes?.byName[zone?.scene]?.plate ?? null;

function drawNextPlate(context, { mission, zoneScenes, spans, index, cameraX, tick }) {
  const next = zonePlate(zoneScenes, mission.zones[index + 1]);
  if (!next) {
    return;
  }

  const middle = cameraX + VIEW_WIDTH / 2;
  const zone = mission.zones[index];
  const here = zonePlate(zoneScenes, zone) ?? {};
  const alpha = turnOf(here, { zone, span: spans[index], middle });
  drawPlate(context, next, { span: spans[index + 1], cameraX, tick, alpha });
}

// the plate of the zone the middle of the screen is in; walking on along the road, the next
// zone's fades in over the last of the stretch, so the far scenery changes without a seam
export function drawZonePlates(painter, setLayer, { mission, zoneScenes, cameraX, game }) {
  const middle = cameraX + VIEW_WIDTH / 2;
  const count = mission.zones.length;
  const spans = mission.zones.map((_, index) => sceneSpan(mission, index));
  const found = spans.findIndex((span) => middle < span.to);
  const index = found < 0 ? count - 1 : found;
  const tick = game?.tickCount;
  const cut = cutAround(mission, zoneScenes, index, middle);
  if (cut) {
    setLayer(0, false);
    drawCutPair(painter.context, { mission, zoneScenes, spans, cameraX, cut, game });
    // past the line, a zone that ends on its own gives way to the next as one with no cut does
    if (cut.left < index && endsOnItsOwn(mission, zoneScenes, index)) {
      drawNextPlate(painter.context, { mission, zoneScenes, spans, index, cameraX, tick });
    }

    return;
  }

  const plate = zonePlate(zoneScenes, mission.zones[index]);
  if (!plate) {
    return;
  }

  setLayer(0, false);
  const where = { span: spans[index], cameraX, tick };
  const shown = { zoneScenes, zone: mission.zones[index], game, theme: mission.theme };
  drawPlateTones(painter.context, shown, where);
  drawDaybreakPlate(painter.context, shown, where);
  drawNextPlate(painter.context, { mission, zoneScenes, spans, index, cameraX, tick });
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
