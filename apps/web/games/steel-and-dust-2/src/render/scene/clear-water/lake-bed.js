import { VIEW_WIDTH } from '../../../config.js';
import { drawStrip } from '../flood/water-sheet.js';
import { clearFrame } from './clear-art.js';
import { DEPTH, drawDown } from './clear-sheets.js';

// what stands just off the screen reaches this far on to it
const ROOM = 56;

// the row a thing's foot is on where it is given none, a little into the floor of a lake
const FOOT = 218;

// the floor's painting stands this far over its bed's row: its weed rises higher than its stones,
// and its sand's top is 40 rows down, 15 under that row
const WEED_ROOM = 25;

// a floor that `fades` comes up out of the deep over its first px and goes down again over its last, in
// steps so wide
const STEP = 2;

const NOTHING = { floor: null, things: [], shoals: [], drifts: 0, loop: 0 };
const known = new WeakMap();

const together = (shared, own) => ({
  ...NOTHING,
  ...shared,
  ...own,
  things: [...(shared.things ?? []), ...(own.things ?? [])],
  shoals: [...(shared.shoals ?? []), ...(own.shoals ?? [])],
});

// what lies under a zone's own water: the set its backdrop has for its scene (`drowned`), and what
// the zone's own `flood` names besides
export function bedOf(flood, { art, mission }) {
  if (!known.has(flood)) {
    const { scene, left } = mission.zones[flood.zone];
    known.set(flood, { ...together(art.drowned?.[scene] ?? {}, flood.drowned ?? {}), left });
  }

  return known.get(flood);
}

// at a gallop the floor goes by under the raft, slower than the water does over it
const goneBy = ({ slide = 0 }, { drifts }) => Math.round(slide * drifts);

// the part of [from, to), offsets of the zone, that the camera sees; null where it sees none
function seen([from, to], { left }, cameraX) {
  const start = Math.max(left + from, cameraX - 8);
  const end = Math.min(left + to, cameraX + VIEW_WIDTH + 8);

  return end > start ? { from: Math.floor(start), to: Math.ceil(end) } : null;
}

function piecesOf([from, to], fades = 0) {
  const steps = Array.from({ length: fades / STEP }, (_, i) => {
    const [first, last] = [from + fades - i * STEP, to - fades + i * STEP];
    const shown = 1 - ((i + 1) * STEP) / (fades + STEP);

    return [
      { span: [first - STEP, first], shown },
      { span: [last, last + STEP], shown },
    ];
  });

  return [{ span: [from + fades, to - fades], shown: 1 }, ...steps.flat()];
}

// the stones and silt before the walls' feet, and the ripples' light on the tops of those stones; `clear` is
// how much of them is seen where a lake goes down into the deep (scene/gallop/swimmers.js)
export function drawFloor(context, flood, { bed, art, cameraX, tick, clear = 1 }) {
  const ground = clearFrame(art, 'lake-floor');
  const light = clearFrame(art, 'lake-floor-light', { tick });
  const shift = bed.left + goneBy(flood, bed);
  const { spans, fades, row } = (ground && bed.floor) || { spans: [] };
  const y = row - WEED_ROOM;
  for (const { span, shown } of spans.flatMap((one) => piecesOf(one, fades))) {
    const part = seen(span, bed, cameraX);
    if (part) {
      drawShown(context, shown * clear, () => {
        drawDown(context, ground.image, { ...part, y, top: 0, foot: DEPTH, shift });
        drawLight(context, light, { ...part, y, shift });
      });
    }
  }
}

function drawShown(context, shown, draw) {
  if (shown === 1) {
    draw();
    return;
  }

  const whole = context.globalAlpha;
  context.globalAlpha = whole * shown;
  draw();
  context.globalAlpha = whole;
}

function drawLight(context, light, strip) {
  if (light) {
    context.globalCompositeOperation = 'lighter';
    drawStrip(context, light.image, strip);
    context.globalCompositeOperation = 'source-over';
  }
}

function spotsOf(offset, { flood, bed, cameraX }) {
  const first = bed.left + offset + goneBy(flood, bed);
  if (!bed.loop) {
    return [first];
  }

  const edge = cameraX - ROOM;
  const near = edge + ((((first - edge) % bed.loop) + bed.loop) % bed.loop);
  const count = Math.ceil((cameraX + VIEW_WIDTH + ROOM - near) / bed.loop);

  return Array.from({ length: Math.max(0, count) }, (_, i) => near + i * bed.loop);
}

const inSpans = (x, half, { floor, left, loop }) =>
  !loop || floor.spans.some(([from, to]) => x - half >= left + from && x + half <= left + to);

const pictureOf = ({ frames = [], period, ...piece }, tick) =>
  frames.length ? frames[Math.floor(tick / period) % frames.length] : piece;

const readyPiece = (pieces, name) => (pieces?.[name]?.ready ? pieces[name] : null);

// drowned things and what grows on the floor, each by its place and the row its foot is on; those
// `behind` lie in the open bays, past the piers
export function drawThings(context, flood, look) {
  const { bed, pieces, cameraX, tick, behind = false, clear = 1 } = look;
  for (const [offset, name, foot = FOOT, plane] of bed.things) {
    const piece = readyPiece(pieces, name);
    const picture = piece && (plane === 'behind') === behind && pictureOf(piece, tick + offset);
    if (picture?.ready) {
      const spots = spotsOf(offset, { flood, bed, cameraX });
      drawShown(context, clear, () => {
        stand(context, picture.image, { spots, foot, bed, cameraX });
      });
    }
  }
}

function stand(context, image, { spots, foot, bed, cameraX }) {
  const half = image.width / 2;
  for (const x of spots) {
    if (x + half > cameraX && x - half < cameraX + VIEW_WIDTH && inSpans(x, half, bed)) {
      context.drawImage(image, Math.round(x - half), foot - image.height);
    }
  }
}
