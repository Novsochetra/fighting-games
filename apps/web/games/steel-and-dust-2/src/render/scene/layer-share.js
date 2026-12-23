import { VIEW_WIDTH } from '../../config.js';
import { clamp } from '../../lib/math.js';
import { zoneShare } from './zone-plates.js';
import { sceneSpan } from './zone-scenes.js';

const shareAlong = ([from, to], zone, cameraX) =>
  clamp((cameraX - zone.left - from) / (to - from), 0, 1);

// a layer may give way within its own zone (`fadeOut`: from and to, the camera's offset into it),
// where the view comes too close for it, or come in on the way (`fadeIn`: a lamp lit as the storm
// darkens, the storm's own curtains)
function ownShare({ fadeIn, fadeOut }, zone, cameraX) {
  const come = fadeIn ? shareAlong(fadeIn, zone, cameraX) : 1;
  const gone = fadeOut ? shareAlong(fadeOut, zone, cameraX) : 0;

  return come * (1 - gone);
}

// a zone whose one cut lies behind it is walked out of over an open end, where its layers give way as
// its plate does; a ride takes the zone away whole
const isOpenAhead = ({ cut, zone, cameraX }) =>
  cut.to === Infinity && !zone.exit && cameraX > zone.left;

// a scene cut on one side only (`cutFades`, zone-cut.js) is whole beside its cut, and fades as ever
// where the road goes on with no cut
function shareBesideCut(mission, index, { cut, cameraX }) {
  const { from, to } = sceneSpan(mission, index);
  const start = Number.isFinite(cut.from) ? Math.max(cameraX, from - VIEW_WIDTH / 2) : cameraX;

  return zoneShare(
    mission,
    index,
    Number.isFinite(cut.to) ? Math.min(start, to - VIEW_WIDTH) : start,
  );
}

function plateShare(layer, { mission, index, zone, cameraX, cut }) {
  if (!layer.fade) {
    return 1;
  }

  if (cut?.fades) {
    return shareBesideCut(mission, index, { cut, cameraX });
  }

  return !cut || isOpenAhead({ cut, zone, cameraX }) ? zoneShare(mission, index, cameraX) : 1;
}

// how much of a layer shows, and whether it is veiled at all: a layer with `fade` shows as much as
// its zone's plate does, so a slow layer whose one copy is still on screen past its zone fades out
// with it; one cut to its stretch (`cut`, zone-cut.js) shows whole
export function layerShare(layer, { mission, index, zone, cameraX, cut = null }) {
  const plate = plateShare(layer, { mission, index, zone, cameraX, cut });

  return {
    share: plate * ownShare(layer, zone, cameraX),
    veiled: Boolean(layer.fade || layer.fadeOut || layer.fadeIn),
  };
}
