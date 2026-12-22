import { VIEW_WIDTH } from '../../../config.js';
import { surfaceAt } from '../../../data/missions/floods.js';
import { groundAt, waterAt } from '../../../sim/stage/terrain.js';
import { drawLights } from '../scene-lights.js';

const ROOM = 80;
const SWELL = 70;
const FLAME = 0.4;
// what the water has pressed up under a deck is out of sight once less than this much of it shows
const LEAST_SEEN = 0.45;

// the open air under the road at x that the water stands in, if it does
const hollowAt = ({ tiles }, x, row) =>
  (tiles?.hollows ?? []).find(
    (hollow) => x >= hollow.from && x < hollow.to && row > hollow.bottom && row <= hollow.floor,
  );

// the row a floating thing's foot is on: `sink` rows under the line where there is water enough,
// else aground, on the bottom or on the bank the water has not reached yet
export function footOf(float, { terrain, zone, tick }) {
  const { x, sink, bob } = float;
  const surface = surfaceAt(terrain, x);
  const afloat = surface + sink + Math.round(bob * Math.sin(tick / SWELL + x));
  if (waterAt(terrain, x) || hollowAt(zone, x, surface)) {
    return afloat;
  }

  return Math.min(afloat, groundAt(terrain, x));
}

const pictureOf = (art, tick) =>
  art.frames?.length ? art.frames[Math.floor(tick / art.period) % art.frames.length] : art;

// where a float lies, and the rows of its top that are gone behind the deck it is pressed against;
// null once it is all but under it, or drowned with the ground over it
export function placeFloat(float, image, scene) {
  const { terrain, zone } = scene;
  const foot = footOf(float, scene);
  const top = foot - image.height;
  const hollow = hollowAt(zone, float.x, surfaceAt(terrain, float.x));
  const hidden = hollow ? Math.max(0, hollow.bottom - top) : 0;
  if (hidden > image.height * (1 - LEAST_SEEN)) {
    return null;
  }

  return { left: Math.round(float.x - image.width / 2), top, hidden };
}

function drawFloat(context, { float, art, image }, scene) {
  const place = placeFloat(float, image, scene);
  if (!place) {
    return;
  }

  const { left, top, hidden } = place;
  const { width } = image;
  const rows = image.height - hidden;
  context.drawImage(image, 0, hidden, width, rows, left, top + hidden, width, rows);

  const lights = (art.lit ?? [])
    .filter(([, y]) => y >= hidden)
    .map(([x, y]) => [left + x, top + y]);
  drawLights(context, { halo: scene.halo, lights, x: 0, tick: scene.tick, flicker: FLAME });
}

// boats, rafts and whatever else rides on a zone's water, over the road's walls and under its
// fighters; the sheet before the road closes over the foot of each
export function drawFloats(context, { flood, ...scene }) {
  const { tiles, tick, cameraX } = scene;
  for (const float of flood.floats) {
    const art = tiles?.dress[float.piece];
    const picture = art?.ready && pictureOf(art, tick);
    const near = float.x > cameraX - ROOM && float.x < cameraX + VIEW_WIDTH + ROOM;
    if (picture?.ready && near) {
      drawFloat(context, { float, art, image: picture.image }, scene);
    }
  }
}
