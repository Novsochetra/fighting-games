import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { ditherCells } from './dither-edge.js';
import { drawFaded, scratchOf } from './soft-cut.js';

// a zone whose scene ends on something standing in front of the road (`cutAt`, an offset from its
// left wall: a pair of forest giants before an open lake) does not fade into the next one: its
// plate and layers stop on that line and the next zone's start on it, both whole
export const cutLine = (mission, zoneScenes, index) => {
  const zone = mission.zones[index];
  const cutAt = zone && zoneScenes?.byName[zone.scene]?.cutAt;

  return cutAt === undefined ? null : zone.left + cutAt;
};

export const cutBlend = (mission, zoneScenes, index) =>
  zoneScenes?.byName[mission.zones[index]?.scene]?.cutBlend ?? 0;

// a cut in the middle of a road (`cutFades`, beside `cutAt`): the two scenes that meet on it still
// fade where their other ends meet a zone with no cut
const fading = (mission, zoneScenes, index) =>
  [index - 1, index].some((at) => zoneScenes?.byName[mission.zones[at]?.scene]?.cutFades)
    ? { fades: true }
    : {};

const between = (before, after) => (before.right + after.left) / 2;

// a zone a ride reaches may keep its cut scene to its own stretch (`cutOwnStart`), so its slow far
// layers never reach back over the zone the ride left, whose scene has no cut of its own; and one a
// ride leaves may end there (`cutOwnEnd`), so they never stand in the sky of the zones after it
function ownStart(mission, zoneScenes, index) {
  const zone = mission.zones[index];
  const before = mission.zones[index - 1];

  return zoneScenes?.byName[zone?.scene]?.cutOwnStart && before ? between(before, zone) : null;
}

export const endsOnItsOwn = (mission, zoneScenes, index) =>
  Boolean(zoneScenes?.byName[mission.zones[index]?.scene]?.cutOwnEnd);

function ownEnd(mission, zoneScenes, index) {
  const zone = mission.zones[index];
  const after = mission.zones[index + 1];

  return endsOnItsOwn(mission, zoneScenes, index) && after ? between(zone, after) : null;
}

const startOf = (mission, zoneScenes, index) =>
  cutLine(mission, zoneScenes, index - 1) ?? ownStart(mission, zoneScenes, index);

const endOf = (mission, zoneScenes, index) =>
  cutLine(mission, zoneScenes, index) ?? ownEnd(mission, zoneScenes, index);

export function zoneCut(mission, zoneScenes, index) {
  const from = startOf(mission, zoneScenes, index);
  const to = endOf(mission, zoneScenes, index);
  if (from === null && to === null) {
    return null;
  }

  const blendFrom = from === null ? 0 : cutBlend(mission, zoneScenes, index - 1);
  const blendTo = to === null ? 0 : cutBlend(mission, zoneScenes, index);

  return {
    from: from ?? -Infinity,
    to: to ?? Infinity,
    ...fading(mission, zoneScenes, index),
    ...(blendFrom && { blendFrom }),
    ...(blendTo && { blendTo }),
  };
}

function coreOf({ cut, cameraX }) {
  const left = Math.max(0, cut.from + (cut.blendFrom ?? 0) / 2 - cameraX);
  const right = Math.min(VIEW_WIDTH, cut.to - (cut.blendTo ?? 0) / 2 - cameraX);

  return { left, right };
}

function clipSoft(context, { cut, cameraX }) {
  const { left, right } = coreOf({ cut, cameraX });
  context.beginPath();
  if (right > left) {
    context.rect(left, 0, right - left, VIEW_HEIGHT);
  }

  const edges = [
    { line: cut.from, width: cut.blendFrom ?? 0, keep: 'after' },
    { line: cut.to, width: cut.blendTo ?? 0, keep: 'before' },
  ];
  for (const edge of edges.filter(({ width, line }) => width > 0 && Number.isFinite(line))) {
    for (const [x, y, size] of ditherCells({ ...edge, line: edge.line - cameraX })) {
      context.rect(x, y, size, size);
    }
  }

  context.clip();
}

// a soft edge only costs its fade where it is on the screen; elsewhere the cut is a plain one
const softOnScreen = (line, width = 0, cameraX) =>
  width > 0 && line + width / 2 - cameraX > 0 && line - width / 2 - cameraX < VIEW_WIDTH;

export function insideCut(context, { cut, cameraX }, draw) {
  const soft =
    softOnScreen(cut.from, cut.blendFrom, cameraX) || softOnScreen(cut.to, cut.blendTo, cameraX);
  const left = Math.max(0, cut.from - (cut.blendFrom ?? 0) / 2 - cameraX);
  const right = Math.min(VIEW_WIDTH, cut.to + (cut.blendTo ?? 0) / 2 - cameraX);
  if (right <= left) {
    return;
  }

  const scratch = soft ? scratchOf(context) : null;
  if (scratch) {
    drawFaded(context, { scratch, cut, cameraX, left, right }, draw);

    return;
  }

  context.save();
  if (soft) {
    clipSoft(context, { cut, cameraX });
  } else {
    context.beginPath();
    context.rect(left, 0, right - left, VIEW_HEIGHT);
    context.clip();
  }

  draw(context);
  context.restore();
}
