import { GRAVITY_WARDEN_COLORS } from '../../../art/warden-colors.js';
import { RING_AT } from '../../../data/enemies/gravity-warden-beats.js';
import { fillRows, fineRect, ringRows } from '../../fx/fine-pixels.js';
import { drawFxFrame } from '../../fx/fx-sheets.js';
import { drawFloorMark } from '../../fx/gravity-warden-marks.js';

const { glow, light, ember, heart, shade } = GRAVITY_WARDEN_COLORS;
const DASH = 10;
const GAP = 4;
const CHEST_UP = 50;

// the line his arm will run along: it reaches out to its end at once, its dashes run the way he will come
function drawLine({ context }, { from, to, y, share }, tick) {
  const way = Math.sign(to - from);
  const long = Math.abs(to - from);
  const step = DASH + GAP;
  const isBright = share < 0.75 || (tick >> 1) % 2 === 0;

  context.globalAlpha = 0.55;
  context.fillStyle = shade;
  fineRect(context, { x: Math.min(from, to), y: y - 1, width: long, height: 3 });

  context.globalAlpha = 1;
  context.fillStyle = isBright ? light : ember;
  for (let far = ((tick * 1.5) % step) - step; far < long; far += step) {
    const [start, end] = [Math.max(0, far), Math.min(long, far + DASH)];
    if (end > start) {
      const [first, last] = [from + way * start, from + way * end];
      fineRect(context, { x: Math.min(first, last), y, width: end - start, height: 1 });
    }
  }

  context.fillStyle = glow;
  fineRect(context, { x: to - 1, y: y - 7, width: 2, height: 15 });
}

export function drawSigns(painter, { duel }) {
  for (const mark of duel.marks) {
    drawFloorMark(painter, { ...mark, tick: duel.time });
  }
}

// over him, so it is seen on his own body too
export function drawSignsOver(painter, { duel }) {
  if (duel.line) {
    drawLine(painter, duel.line, duel.time);
  }
}

const BALLS = [0.3, 0.68];

export function drawBall(painter, sheets, { ball }) {
  if (!ball) {
    return;
  }

  const { x, y, share } = ball;
  const frame = 1 + BALLS.filter((from) => share >= from).length;
  drawFxFrame(painter, sheets, { name: 'wardenSun', frame, x, y });
}

// the ring that bursts from his chest at the end of the pull
export function drawRingOfLight({ context }, { boss, y, floor }) {
  const { burst } = boss.duel;
  if (burst === null || burst >= 1) {
    return;
  }

  const reach = RING_AT.half * (0.35 + 0.65 * burst);
  const isYoung = burst < 0.45;
  const chest = y - CHEST_UP;
  context.fillStyle = isYoung ? light : ember;
  fillRows(context, { x: boss.x, y: chest, rows: ringRows(reach, reach * 0.8, isYoung ? 12 : 6) });
  fillRows(context, { x: boss.x, y: floor, rows: ringRows(reach, reach * 0.12 + 2, 6) });
  context.fillStyle = isYoung ? heart : glow;
  fillRows(context, { x: boss.x, y: chest, rows: ringRows(reach - 1, reach * 0.8 - 1, 4) });
  fillRows(context, { x: boss.x, y: floor, rows: ringRows(reach - 1, reach * 0.12 + 1, 2) });
}

export function drawLastLight(painter, sheets, { lastLight: ball, time }) {
  if (ball && (ball.dims === 0 || (time >> 1) % 2 === 0)) {
    drawFxFrame(painter, sheets, { name: 'wardenSun', frame: 0, x: ball.x, y: ball.y });
  }
}
