import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';

// a zone whose scene ends on something standing in front of the road (`cutAt`, an offset from its
// left wall: a pair of forest giants before an open lake) does not fade into the next one: its
// plate and layers stop on that line and the next zone's start on it, both whole
export const cutLine = (mission, zoneScenes, index) => {
  const zone = mission.zones[index];
  const cutAt = zone && zoneScenes?.byName[zone.scene]?.cutAt;

  return cutAt === undefined ? null : zone.left + cutAt;
};

export function zoneCut(mission, zoneScenes, index) {
  const from = cutLine(mission, zoneScenes, index - 1);
  const to = cutLine(mission, zoneScenes, index);
  if (from === null && to === null) {
    return null;
  }

  return { from: from ?? -Infinity, to: to ?? Infinity };
}

export function insideCut(context, { cut, cameraX }, draw) {
  const left = Math.max(0, cut.from - cameraX);
  const right = Math.min(VIEW_WIDTH, cut.to - cameraX);
  if (right <= left) {
    return;
  }

  context.save();
  context.beginPath();
  context.rect(left, 0, right - left, VIEW_HEIGHT);
  context.clip();
  draw();
  context.restore();
}
