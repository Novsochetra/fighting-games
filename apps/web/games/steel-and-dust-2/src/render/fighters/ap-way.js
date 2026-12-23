import { AP_COLORS } from '../../art/ap-colors.js';
import { curveThrough, eased, spotsAlong } from '../fx/curves.js';
import { PIXEL, fineRect } from '../fx/fine-pixels.js';

const MOTES = { gap: 3.5, runs: 0.25, size: 1, near: 1.5 };
// the marks lie eight pixels apart, and the ground under them has steps in it
const CURVE = { eased: 2, steps: 4 };
const POINT = [0, 2, 4];

const smoothWay = (marks) => curveThrough(eased(marks, CURVE.eased), CURVE.steps);

// motes of her light on their way along where she will come, each with its `share` of it behind it
export const motesOn = (marks, tick) =>
  spotsAlong(smoothWay(marks), { gap: MOTES.gap, from: (tick * MOTES.runs) % MOTES.gap });

function drawMote(context, { x, y }, size) {
  const box = { x: x - size / 2, y: y - size / 2, width: size, height: size };
  fineRect(context, box);
}

// where she climbs out again
function drawPoint(context, { x, y }, direction) {
  context.fillStyle = AP_COLORS.mote;
  for (const back of POINT) {
    for (const side of [-1, 1]) {
      drawMote(context, { x: x - direction * back, y: y + side * back }, MOTES.near);
    }
  }
}

// a thin run of motes shows the way she will come, brighter the nearer its end, and all of it once it is
// set; it ends in a point, or on the thorns that will catch her (ap-thorn-light.js)
export function drawWay(context, { ai, move, moveTime }, tick) {
  const { swoop } = ai;
  if (!swoop || moveTime >= move.startup) {
    return;
  }

  const { marks, isSet, caughtBy, direction } = swoop;
  const { motes } = AP_COLORS;
  const flash = isSet && (tick >> 2) & 1 ? PIXEL : 0;
  for (const mote of motesOn(marks, tick)) {
    const step = Math.floor(mote.share * motes.length) + (isSet ? 1 : 0);
    context.fillStyle = motes[Math.min(motes.length - 1, step)];
    context.globalAlpha = Math.min(1, 0.7 + 0.3 * mote.share + flash);
    drawMote(context, mote, mote.share > (isSet ? 0.3 : 0.65) ? MOTES.near : MOTES.size);
  }

  context.globalAlpha = 1;
  if (!caughtBy) {
    drawPoint(context, marks[marks.length - 1], direction);
  }
}
