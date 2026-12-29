import { GRAVITY_WARDEN_COLORS } from '../../art/warden-colors.js';
import { SUN_AT } from '../../data/enemies/gravity-warden-beats.js';
import { STONE_HALF, isFalling, markShare } from '../../sim/hazards/gravity-warden-stones.js';
import { BURSTS_FOR, hasBurst, sunShare } from '../../sim/hazards/gravity-warden-sun.js';
import { WAVE } from '../../sim/hazards/gravity-warden-wave.js';
import { PIXEL, fillRows, fineRect, flicker, ringRows } from './fine-pixels.js';
import { drawFxFrame } from './fx-sheets.js';
import { drawFloorMark } from './gravity-warden-marks.js';

const { glow, light, ember, heart } = GRAVITY_WARDEN_COLORS;
const SPARK_HALF = 16;
const BALL_HALF = 21;
// from here down a blow can reach the ball, and it shows it
const IN_REACH = 74;

function waveFrame({ time, sinksAt }) {
  if (time < WAVE.rises) {
    return time < 4 ? 2 : 1;
  }

  if (time < sinksAt) {
    return (time >> 2) % 2;
  }

  return Math.min(3, 1 + Math.floor((time - sinksAt) / 5));
}

function drawWave(painter, wave, sheets) {
  const { x, y, direction: facing } = wave;
  drawFxFrame(painter, sheets, { name: 'wardenWave', frame: waveFrame(wave), x, y: y + 1, facing });
}

const FALL_LINES = [
  [-4, 14],
  [0, 22],
  [4, 12],
];

function drawStone(painter, stone, sheets) {
  const { x, y, frame, time, falls } = stone;
  const { context } = painter;
  if (isFalling(stone)) {
    context.fillStyle = light;
    for (const [aside, long] of FALL_LINES) {
      const height = Math.min(long, (time - falls) * 2);
      fineRect(context, { x: x + aside, y: y - 10 - height, width: PIXEL, height });
    }
  }

  const bob = isFalling(stone) || !stone.hangs ? 0 : Math.round(Math.sin(time * 0.09 + frame * 2));
  drawFxFrame(painter, sheets, { name: 'wardenStone', frame, x, y: y - 4 + bob });
}

const stoneMark = (painter, stone) => {
  if (stone.marked) {
    const { to, floor, time } = stone;
    const half = STONE_HALF;
    drawFloorMark(painter, { x: to, floor, half, share: markShare(stone), tick: time });
  }
};

function drawBurst({ context }, { x, floor, time, lasts }, half) {
  const share = Math.min(1, (time - lasts + 1) / BURSTS_FOR);
  const reach = half * (0.35 + 0.65 * share);
  context.fillStyle = share < 0.4 ? heart : light;
  fillRows(context, { x, y: floor - 1, rows: ringRows(reach, reach * 0.22, 4) });
  context.fillStyle = share < 0.4 ? glow : ember;
  fillRows(context, { x, y: floor - reach * 0.5, rows: ringRows(reach * 0.8, reach * 0.62, 3) });
}

function drawGrains({ context }, { x, y, time }) {
  for (let i = 0; i < 7; i++) {
    const age = (time + i * 5) % 26;
    const aside = (flicker(i, Math.floor((time + i * 5) / 26)) - 0.5) * 34;
    context.fillStyle = i % 2 ? light : ember;
    fineRect(context, { x: x + aside, y: y + 14 - age * 1.7, width: 1, height: 1 });
  }
}

function drawSun(painter, ball, sheets) {
  if (hasBurst(ball)) {
    drawBurst(painter, ball, SUN_AT.bursts);
    return;
  }

  const { x, y, floor, time } = ball;
  drawGrains(painter, ball);
  drawFxFrame(painter, sheets, { name: 'wardenSun', frame: 3, x, y });
  if (floor - y < IN_REACH) {
    const wide = BALL_HALF + 3 + ((time >> 2) % 2) * 2;
    painter.context.fillStyle = heart;
    fillRows(painter.context, { x, y, rows: ringRows(wide, wide, 2) });
  }
}

const sunMark = (half) => (painter, ball) => {
  if (!hasBurst(ball)) {
    const { to: x, floor, time: tick } = ball;
    drawFloorMark(painter, { x, floor, half, share: sunShare(ball), tick });
  }
};

function drawSpark(painter, ball, sheets) {
  if (hasBurst(ball)) {
    drawBurst(painter, ball, SPARK_HALF);
    return;
  }

  drawFxFrame(painter, sheets, { name: 'wardenSun', frame: 0, x: ball.x, y: ball.y });
}

// struck back it leaves smaller ones of itself on its way
function drawSunBack(painter, ball, sheets) {
  const { x, y, trail = [] } = ball;
  trail.forEach((spot, i) => {
    drawFxFrame(painter, sheets, { name: 'wardenSun', frame: Math.min(1, i), ...spot });
  });
  drawFxFrame(painter, sheets, { name: 'wardenSun', frame: 2, x, y });
}

export const GRAVITY_WARDEN_DRAWERS = {
  wardenWave: drawWave,
  wardenStone: drawStone,
  wardenSun: drawSun,
  wardenSpark: drawSpark,
  wardenSunBack: drawSunBack,
};

export const GRAVITY_WARDEN_MARKS = {
  wardenStone: stoneMark,
  wardenSun: sunMark(SUN_AT.bursts),
  wardenSpark: sunMark(SPARK_HALF),
};
