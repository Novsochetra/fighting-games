import { BOAT_KINDS } from '../../data/boats.js';
import { goesDown, placeOf } from './boat-pictures.js';
import { drawSprite } from './boat-water.js';
import { boatsOnScreen, sailing, wakePoints, waterlineOf } from './boats-under-way.js';

const RIPPLE_TICKS = 13;
const CURL_TICKS = 6;
// the row of each sheet that lies on the hull's waterline
const LINE = { hull: 1, bow: 4, wake: 6 };

const isMirrored = (boat) => Boolean(BOAT_KINDS[boat.kind].mirror) && !goesDown(boat);

function drawSheet(context, { sheets, kind, line, period, tick, left, turned, waterline }) {
  if (!sheets.ready[kind]) {
    return;
  }

  const image = sheets.images[kind];
  const { frames } = BOAT_KINDS[kind];
  const width = image.width / frames;
  const place = { x: left(width), y: waterline - line, turned, width };
  drawSprite(context, image, { ...place, frame: Math.floor(tick / period) % frames });
}

function drawMirror(painter, { boat, sheets, tick }) {
  const kind = BOAT_KINDS[boat.kind];
  const { mirror } = kind;
  const hull = placeOf(sheets.images[boat.kind], { boat, picture: kind, kind, tick });
  const look = { sheets, tick, waterline: waterlineOf(boat) };
  const middle = hull.x + hull.width / 2;
  drawSheet(painter.context, {
    ...look,
    kind: mirror.hull,
    line: LINE.hull,
    period: RIPPLE_TICKS,
    turned: hull.turned,
    left: (width) => middle - width / 2,
  });
  if (!sailing(boat)) {
    return;
  }

  const { facing } = wakePoints(boat, tick);
  const [right, left] = [hull.x + hull.width - mirror.inset, hull.x + mirror.inset];
  const thrown = { ...look, period: CURL_TICKS, turned: facing < 0 };
  drawSheet(painter.context, {
    ...thrown,
    kind: mirror.bow,
    line: LINE.bow,
    left: (width) => (facing > 0 ? right : left - width),
  });
  drawSheet(painter.context, {
    ...thrown,
    kind: mirror.wake,
    line: LINE.wake,
    left: (width) => (facing > 0 ? left - width : right),
  });
}

// what a boat shows and throws on the near water, over that water's own swell, where its kind has pictures of it
// (`mirror`)
export function drawBoatMirrors(painter, { boats, sheets, cameraX, tick }) {
  for (const boat of boatsOnScreen({ boats: boats ?? [], cameraX }).filter(isMirrored)) {
    if (sheets?.ready[boat.kind]) {
      drawMirror(painter, { boat, sheets, tick });
    }
  }
}
