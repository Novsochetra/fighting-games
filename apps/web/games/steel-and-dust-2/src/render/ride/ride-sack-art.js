import { COLORS } from '../../art/colors.js';
import { clamp } from '../../lib/math.js';
import { SACK, SACK_REACH } from '../../sim/stage/ride-sack.js';
import { drawText } from '../text/draw-text.js';
import { isDrawable } from './ride-art.js';

// how high over the deck its foot hangs, its knot under the status bars, before it is let go
const HANGS = 86;
// the picture's rows: the rope it hangs by down to the knot, and the sling under that to its brim
const ROPE = 120;
const SLING = 12;
const COMES_IN = 12;
const LANDS = SACK.warn + SACK.fall;

// its shadow on the planks, wider as the sack comes, in a red that blinks as a boss's blow is marked
function drawShadow(painter, { x, floor, time, near, colors }) {
  const wide = Math.round(SACK_REACH * (1 + 0.3 * near));
  const lit = time >= SACK.warn || time % 12 >= 5;
  painter.alpha(0.6).use(colors.ropeEdge);
  painter.rect(x - wide, floor, wide * 2, 4).rect(x - wide + 3, floor - 1, wide * 2 - 6, 6);
  painter.alpha(lit ? 0.9 : 0.4).use(COLORS.red);
  painter.rect(x - wide, floor + 1, wide * 2, 2);
  painter.alpha(1);
}

// a "!" three times the letters' size jumps over the spot, clear of a standing hero's head, faster at
// the last
function drawMark(painter, { x, floor, time }) {
  const beat = time > SACK.warn - 16 ? 8 : 16;
  if (time % beat < beat / 4) {
    return;
  }

  drawText(painter, '!', {
    x: x + 1,
    y: floor - 64 - (time % beat < beat / 2 ? 2 : 0),
    color: time % beat < beat / 2 ? COLORS.gold : COLORS.red,
    scale: 3,
    align: 'center',
    edged: true,
  });
}

function drawGrit(painter, { x, floor, time, colors }) {
  painter.use(colors.dust);
  for (let i = 0; i < 8; i++) {
    const y = floor - 104 + ((time * 3 + i * 29) % 98);
    painter.rect(x - 11 + ((i * 7) % 23), y, i % 3 ? 1 : 2, 2);
  }
}

// it swings in on its rope and hangs there, jerking as the knot is worked loose
function hanging(time) {
  const inFrom = Math.max(0, COMES_IN - time) * 5;
  const jerk = time > SACK.warn - 20 ? 2 : 1;

  return { x: Math.round(Math.sin(time * 0.5) * jerk), y: -HANGS - inFrom };
}

const fallen = (near) => ({ x: 0, y: Math.round(-HANGS * (1 - near * near)) });

function topRow(time) {
  if (time < SACK.warn) {
    return 0;
  }

  return time < LANDS ? ROPE : ROPE + SLING;
}

function drawFrom(painter, image, { x, foot, from }) {
  const { width, height } = image;
  const rows = height - from;
  const place = [Math.round(x - width / 2), foot - rows, width, rows];
  painter.context.drawImage(image, 0, from, width, rows, ...place);
}

function drawWarning(painter, look) {
  drawShadow(painter, look);
  drawGrit(painter, look);
  drawMark(painter, look);
}

const isGone = (time) => time > LANDS + SACK.lies - 16 && time % 6 < 3;

export function drawSack(painter, { ride, art, colors }) {
  const { sack } = ride;
  const { time = Infinity } = sack ?? {};
  if (time >= LANDS + SACK.lies || !isDrawable(art?.sack)) {
    return;
  }

  const { x } = sack;
  const { to } = ride;
  const near = clamp((time - SACK.warn) / SACK.fall, 0, 1);
  if (time < LANDS) {
    drawWarning(painter, { x, floor: to.floor, time, near, colors });
  }

  const place = time < SACK.warn ? hanging(time) : fallen(near);
  if (!isGone(time)) {
    drawFrom(painter, art.sack.image, {
      x: x + place.x,
      foot: to.floor + place.y,
      from: topRow(time),
    });
  }
}
