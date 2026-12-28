import { HIVE_TITAN_COLORS } from '../../../art/hive-titan-colors.js';
import { GONG_UP } from '../../../sim/bosses/hive-titan/gongs.js';
import { PIXEL, fillRows, fineRect, ringRows } from '../../fx/fine-pixels.js';
import { drawFxFrame } from '../../fx/fx-sheets.js';

const PLINTH_UP = 16;
const REST = 0;
const GLINT = { frames: [1, 2, 3], every: 46, hold: 4 };
const SWING = { frames: [4, 5, 4, 6, 7, 6, 4, 7, 5, 7], hold: 5 };
const SPENT = 8;
const CALLS = { from: 15, out: 15 };
// the length of its arms, in screen pixels
const STAR = { from: 10, hold: 3, arms: [5, 11, 18, 24, 18, 12, 7, 4], x: -6, y: -7 };

function swingFrame(age) {
  return SWING.frames[Math.floor(age / SWING.hold)] ?? null;
}

function gongFrame(gong, { time }) {
  const swing = gong.struckAt === null ? null : swingFrame(time - gong.struckAt);
  if (swing !== null) {
    return swing;
  }

  return gong.ready ? (GLINT.frames[Math.floor((time % GLINT.every) / GLINT.hold)] ?? REST) : SPENT;
}

function drawReadyRings(painter, { x, y, time }) {
  const { context } = painter;
  for (const late of [0, GLINT.every / 2]) {
    const share = ((time + late) % GLINT.every) / GLINT.every;
    const radius = CALLS.from + CALLS.out * share;
    painter.alpha((1 - share) * 0.8);
    context.fillStyle = HIVE_TITAN_COLORS.ring[2];
    fillRows(context, { x, y, rows: ringRows(radius, radius, share < 0.5 ? 2 : 1) });
  }

  painter.alpha(1);
}

function drawStar(context, { x, y, time }) {
  const arm = STAR.arms[Math.floor(((time % GLINT.every) - STAR.from) / STAR.hold)];
  if (!arm) {
    return;
  }

  const middle = { x: x + STAR.x, y: y + STAR.y };
  for (const [tone, long, thick] of [
    [2, arm, 1],
    [3, arm * 0.7, 2],
    [3, arm * 0.3, 4],
  ]) {
    const [far, half] = [long * PIXEL, (thick * PIXEL) / 2];
    context.fillStyle = HIVE_TITAN_COLORS.ring[tone];
    for (const [wide, tall] of [
      [far, half],
      [half, far],
    ]) {
      const box = { width: wide * 2, height: tall * 2 };
      fineRect(context, { x: middle.x - wide, y: middle.y - tall, ...box });
    }
  }
}

export function drawGongs(painter, { sheets, places, duel, floor }) {
  places.forEach((x, i) => {
    const gong = duel?.gongs[i];
    const frame = gong ? gongFrame(gong, duel) : REST;
    if (gong?.ready) {
      drawReadyRings(painter, { x, y: floor - GONG_UP, time: duel.time });
    }

    drawFxFrame(painter, sheets, { name: 'hiveTitanGong', frame, x, y: floor - PLINTH_UP });
    if (gong?.ready) {
      drawStar(painter.context, { x, y: floor - GONG_UP, time: duel.time });
    }
  });
}
