import { COLORS } from '../../../art/colors.js';
import { FX_COLORS } from '../../../art/fx-colors.js';
import { HIVE_TITAN_COLORS } from '../../../art/hive-titan-colors.js';
import { RINGS } from '../../../data/enemies/hive-titan-beats.js';
import { GAP_TALL } from '../../../sim/bosses/hive-titan/ring-strike.js';
import {
  PIXEL,
  ellipseRows,
  fillRows,
  fineRect,
  flicker,
  inLight,
  snap,
} from '../../fx/fine-pixels.js';

// the tones of a ring's band, each [how far outside its middle it begins, how far it ends]: dark, deep gold, gold,
// the white heart, and dark again inside
const BANDS = [
  [4, 0],
  [3, 1],
  [1.5, 2],
  [0.5, 3],
];
const BEAD = 3;

const halfAt = (radius, dy) => Math.sqrt(Math.max(0, radius ** 2 - dy ** 2));

function fillBandRow(context, { ring, dy, side, reach }) {
  const outer = halfAt(ring.radius + reach, dy);
  const inner = halfAt(Math.max(0, ring.radius - reach), dy);
  const [near, far] = [snap(inner), Math.max(snap(outer), snap(inner) + PIXEL)];
  const left = side > 0 ? ring.x + near : ring.x - far;
  if (outer > 0) {
    context.fillRect(snap(left), ring.y + dy, far - near, PIXEL);
  }
}

function drawBand(context, ring, { reach, tone, floor }) {
  context.fillStyle = HIVE_TITAN_COLORS.ring[tone];
  const top = Math.max(-ring.radius - reach, -ring.y);
  const gapFrom = floor - GAP_TALL - ring.y;
  for (let dy = snap(top); dy < floor - ring.y; dy += PIXEL) {
    for (const side of [-1, 1]) {
      if (side !== ring.gap || dy < gapFrom) {
        fillBandRow(context, { ring, dy, side, reach });
      }
    }
  }
}

function drawEnds(context, ring, floor) {
  const dy = floor - GAP_TALL - ring.y;
  const ends = [
    [ring.x + ring.gap * halfAt(ring.radius, dy), ring.y + dy],
    [ring.x - ring.gap * halfAt(ring.radius, floor - ring.y), floor - 1],
  ];
  for (const [x, y] of ends) {
    context.fillStyle = HIVE_TITAN_COLORS.ring[1];
    fillRows(context, { x, y, rows: ellipseRows(BEAD + 1.5, BEAD + 1.5) });
    context.fillStyle = HIVE_TITAN_COLORS.ring[3];
    fillRows(context, { x, y, rows: ellipseRows(BEAD, BEAD) });
  }
}

function drawSides(painter, ring, { floor, time, left, right }) {
  const { context } = painter;
  const waits = ring.age < RINGS.wait;
  const reach = Math.min(ring.radius, (right - left) / 2);
  const side = (way) => ({ x: way > 0 ? ring.x : ring.x - reach, y: floor - 0.5, width: reach });

  const blinks = (time >> 2) & 1 ? 1 : 0.55;
  painter.alpha((waits ? 0.62 : 0.4) * blinks);
  context.fillStyle = COLORS.red;
  fineRect(context, { ...side(-ring.gap), height: 5 });
  context.fillStyle = FX_COLORS.dangerLight;
  fineRect(context, { ...side(-ring.gap), height: 1 });

  painter.alpha(waits ? 0.75 : 0.5);
  context.fillStyle = HIVE_TITAN_COLORS.way;
  fineRect(context, { ...side(ring.gap), height: 1.5 });
  painter.alpha(1);
}

// tall and pale, so it is seen from across the screen
function drawWay(painter, ring, floor) {
  const { context } = painter;
  const x = ring.x + ring.gap * halfAt(ring.radius, 0);
  inLight(context, () => {
    context.fillStyle = HIVE_TITAN_COLORS.way;
    for (let i = 0; i < 4; i++) {
      painter.alpha(0.07 + 0.05 * flicker(i, ring.age >> 3));
      const half = 11 - i * 2.5;
      fineRect(context, { x: x - half, y: floor - GAP_TALL, width: half * 2, height: GAP_TALL });
    }
  });
  painter.alpha(1);
}

export function drawRings(painter, duel) {
  const { context } = painter;
  for (const ring of duel.rings) {
    const waits = ring.age < RINGS.wait;
    drawSides(painter, ring, duel);
    drawWay(painter, ring, duel.floor);
    painter.alpha(waits && (duel.time >> 2) & 1 ? 0.5 : 1);
    BANDS.forEach(([reach, tone]) => drawBand(context, ring, { reach, tone, floor: duel.floor }));
    drawEnds(context, ring, duel.floor);
    painter.alpha(1);
  }
}
