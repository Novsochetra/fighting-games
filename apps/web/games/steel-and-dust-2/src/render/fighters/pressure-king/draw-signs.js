import { KING_COLORS } from '../../../art/king-colors.js';
import { harpoonRow } from '../../../sim/hazards/pressure-king-harpoon.js';
import { drawFloorMark } from '../../fx/pressure-king-marks.js';
import { fillBar } from '../../fx/whole-pixels.js';

const { heart, glow, light, ember, shade } = KING_COLORS;
const DASH = { long: 9, step: 14, runs: 2 };
const HURTS = 8;
const LANE = { step: 26, arm: 7, runs: 2.2 };

const isBright = (share, tick) => share < 0.7 || (tick >> 1) % 2 === 0;

// the row the harpoon will fly along, from his muzzle down to it and on to the wall, as high as it strikes
function drawLine({ context }, { from, to, row, share }, tick) {
  const way = Math.sign(to - from.x);
  const long = Math.abs(to - from.x);
  const shown = long * Math.min(1, share * 2.4);
  const rowAt = (far) => harpoonRow({ from, row }, far);

  context.fillStyle = light;
  context.globalAlpha = 0.1 + 0.12 * share;
  const level = { x: way < 0 ? to : from.x + 50, y: row - HURTS, height: HURTS * 2 };
  fillBar(context, { ...level, width: Math.max(0, shown - 50) });
  context.globalAlpha = 1;

  for (let far = (tick * DASH.runs) % DASH.step; far < shown; far += DASH.step) {
    for (let i = 0; i < DASH.long && far + i < shown; i++) {
      const [x, y] = [from.x + way * (far + i), rowAt(far + i)];
      context.fillStyle = shade;
      fillBar(context, { x, y: y - 1, width: 1, height: 3 });
      context.fillStyle = isBright(share, tick) ? glow : ember;
      fillBar(context, { x, y, width: 1 });
    }
  }

  if (shown >= long) {
    context.fillStyle = isBright(share, tick) ? heart : light;
    fillBar(context, { x: to - (way > 0 ? 3 : 0), y: row - HURTS, width: 3, height: HURTS * 2 });
  }
}

function drawArrow(context, { x, floor, way, arm }) {
  for (let i = 0; i < arm; i++) {
    const back = x - way * i;
    fillBar(context, { x: back - 1, y: floor - 6 - i, width: 3 });
    fillBar(context, { x: back - 1, y: floor - 6 + i, width: 3 });
  }
}

function drawLane({ context }, { from, to, floor, share }, tick) {
  const way = Math.sign(to - from);
  const long = Math.abs(to - from);
  context.fillStyle = light;
  context.globalAlpha = 0.14 + 0.14 * share;
  fillBar(context, { x: Math.min(from, to), y: floor - 2, width: long, height: 4 });
  context.globalAlpha = 1;
  const shown = long * Math.min(1, share * 2.4);
  for (let far = (tick * LANE.runs) % LANE.step; far < shown; far += LANE.step) {
    const arrow = { x: from + way * far, floor, way, arm: LANE.arm };
    context.fillStyle = shade;
    drawArrow(context, { ...arrow, floor: floor + 1 });
    context.fillStyle = isBright(share, tick) ? glow : ember;
    drawArrow(context, arrow);
  }
}

export function drawSigns(painter, { duel }) {
  const { mark, line, run, time } = duel;
  if (mark) {
    drawFloorMark(painter, { ...mark, tick: time });
  }

  if (line) {
    drawLine(painter, line, time);
  }

  if (run) {
    drawLane(painter, run, time);
  }
}
