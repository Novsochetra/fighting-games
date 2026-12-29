import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { ditherCells } from './dither-edge.js';
import { drawFaded, scratchOf, softEdges } from './soft-cut.js';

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

// the two scenes give way to one another pixel by pixel over the blend (`cutGrain`), neither ever half there
const isGrained = (mission, zoneScenes, index) =>
  Boolean(zoneScenes?.byName[mission.zones[index]?.scene]?.cutGrain);

export const cutGrain = (mission, zoneScenes, index) =>
  isGrained(mission, zoneScenes, index - 1) || isGrained(mission, zoneScenes, index);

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

const blendOf = (name, line, blend) => (line !== null && blend ? { [name]: blend } : {});

export function zoneCut(mission, zoneScenes, index) {
  const from = startOf(mission, zoneScenes, index);
  const to = endOf(mission, zoneScenes, index);
  if (from === null && to === null) {
    return null;
  }

  return {
    from: from ?? -Infinity,
    to: to ?? Infinity,
    ...fading(mission, zoneScenes, index),
    ...blendOf('blendFrom', from, cutBlend(mission, zoneScenes, index - 1)),
    ...blendOf('blendTo', to, cutBlend(mission, zoneScenes, index)),
    ...(cutGrain(mission, zoneScenes, index) && { grain: true }),
  };
}

// what stands on the cut itself (`uncut`, the trees the cut hides behind) is never cut, and what already shows from the
// zone before (`uncut: 'start'`, a storm coming up over the lake) only where its own zone ends, and what shows on into the
// next one (`uncut: 'end'`, the towers over the lake) only where it starts
const OPEN = {
  start: { from: -Infinity, blendFrom: 0 },
  end: { to: Infinity, blendTo: 0 },
};

// a layer may end on a line of its own, whole up to it (`endsAt`, an offset from its zone's left wall): behind something
// that stands on the road and hides both sides of it
const ownLine = ({ endsAt }, zone) =>
  endsAt === undefined ? null : { to: zone.left + endsAt, blendTo: 0 };

// a layer may belong to one stretch of its zone (`within`: from and to, offsets from the zone's left wall): a cave's
// walls begin at its mouth while the valley outside still fills the rest of the screen
const stretchOf = ({ within: [from, to] }, { left }) => ({ from: left + from, to: left + to });

export function layerCut(layer, { mission, zoneScenes, index }) {
  if (layer.within) {
    return stretchOf(layer, mission.zones[index]);
  }

  const cut = layer.uncut === true ? null : zoneCut(mission, zoneScenes, index);
  const end = ownLine(layer, mission.zones[index]);
  if (!cut) {
    return end && { from: -Infinity, ...end };
  }

  return { ...cut, ...OPEN[layer.uncut], ...end };
}

function coreOf({ cut, cameraX }) {
  const lay = cut.grain ? Math.round : (x) => x;
  const left = Math.max(0, lay(cut.from + (cut.blendFrom ?? 0) / 2 - cameraX));
  const right = Math.min(VIEW_WIDTH, lay(cut.to - (cut.blendTo ?? 0) / 2 - cameraX));

  return { left, right };
}

function clipSoft(context, { cut, cameraX }) {
  const { left, right } = coreOf({ cut, cameraX });
  context.beginPath();
  if (right > left) {
    context.rect(left, 0, right - left, VIEW_HEIGHT);
  }

  for (const edge of softEdges(cut)) {
    for (const [x, y, size] of ditherCells({ ...edge, line: edge.line - cameraX })) {
      context.rect(x, y, size, size);
    }
  }

  context.clip();
}

// a soft edge only costs its fade where it is on the screen; elsewhere the cut is a plain one
const softOnScreen = (line, width = 0, cameraX) =>
  width > 0 && line + width / 2 - cameraX > 0 && line - width / 2 - cameraX < VIEW_WIDTH;

// a grained edge lies on whole columns, as its mask does, or half a column of the scene shows beside it
function endsOf({ cut, cameraX }) {
  const lay = cut.grain ? Math.round : (x) => x;

  return {
    left: Math.max(0, lay(cut.from - (cut.blendFrom ?? 0) / 2 - cameraX)),
    right: Math.min(VIEW_WIDTH, lay(cut.to + (cut.blendTo ?? 0) / 2 - cameraX)),
  };
}

// a fade is a picture as large as the screen laid over it, so one with nothing on it (`isEmpty`) is left out
export function insideCut(context, { cut, cameraX, isEmpty = false }, draw) {
  const soft =
    softOnScreen(cut.from, cut.blendFrom, cameraX) || softOnScreen(cut.to, cut.blendTo, cameraX);
  const { left, right } = endsOf({ cut, cameraX });
  if (right <= left) {
    return;
  }

  const scratch = soft ? scratchOf(context) : null;
  if (scratch) {
    if (!isEmpty) {
      drawFaded(context, { scratch, cut, cameraX, left, right }, draw);
    }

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
