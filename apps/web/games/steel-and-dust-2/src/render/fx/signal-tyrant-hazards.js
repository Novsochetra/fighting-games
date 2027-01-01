import { SIGNAL_TYRANT_COLORS } from '../../art/tyrant-colors.js';
import { FLOOD_TALL } from '../../data/enemies/signal-tyrant-beats.js';
import { columnShare, warnShare } from '../../sim/hazards/signal-tyrant-column.js';
import { WAVE } from '../../sim/hazards/signal-tyrant-wave.js';
import { PIXEL, fillRows, fineRect, flicker, ringRows } from './fine-pixels.js';
import { drawFxFrame, fxFrameAt } from './fx-sheets.js';
import { drawFloorMark, drawLightColumn, drawThreadOfColumn } from './signal-tyrant-marks.js';

const { heart, glow, light, ember, deep } = SIGNAL_TYRANT_COLORS;
const BOLT_FRAMES = [1, 2, 3, 2];
const STEP = 4;

const isDown = ({ time, warn }) => time >= warn;

function drawBolt(painter, { x, y, time, direction }, sheets) {
  const frame = time < 4 ? 0 : BOLT_FRAMES[(time >> 2) % BOLT_FRAMES.length];
  drawFxFrame(painter, sheets, { name: 'tyrantBolt', frame, x, y, facing: -direction });
}

function drawBurst(painter, { x, y, time }, sheets) {
  drawFxFrame(painter, sheets, {
    name: 'tyrantBurst',
    frame: fxFrameAt('tyrantBurst', time),
    x,
    y,
  });
}

function waveFrame({ time, sinksAt }) {
  if (time < WAVE.rises) {
    return time < 4 ? 0 : 1;
  }

  return time < sinksAt ? 1 + ((time >> 2) % 2) : 3;
}

function drawWave(painter, wave, sheets) {
  const { x, y, direction, time, sinksAt } = wave;
  const sinks = Math.max(0, (time - sinksAt) / WAVE.sinks);
  if (sinks < 0.5 || (time >> 1) % 2 === 0) {
    const frame = waveFrame(wave);
    drawFxFrame(painter, sheets, { name: 'tyrantWave', frame, x, y: y + 1, facing: -direction });
  }
}

function drawColumn(painter, column) {
  const { x, floor, half, time: tick } = column;
  if (isDown(column)) {
    drawLightColumn(painter, { x, floor, half, share: columnShare(column), tick });
  } else {
    drawThreadOfColumn(painter, { x, floor, tick });
  }
}

const columnMark = (painter, column) => {
  if (!isDown(column)) {
    const { x, floor, half, time: tick } = column;
    drawFloorMark(painter, { x, floor, half, share: warnShare(column), tick });
  }
};

function drawFilling({ context }, { x, floor, half, time, warn }) {
  const share = time / warn;
  const isBright = share < 0.72 || (time >> 1) % 2 === 0;
  context.globalAlpha = 0.2 + share * 0.3;
  context.fillStyle = isBright ? light : ember;
  for (let left = x - half; left < x + half; left += STEP) {
    const height = (2 + 7 * share) * (0.5 + flicker(left | 0, time >> 3) * 0.5);
    fineRect(context, { x: left, y: floor - height, width: STEP, height });
  }

  context.globalAlpha = 1;
  context.fillStyle = isBright ? glow : ember;
  fineRect(context, { x: x - half, y: floor - 1, width: half * 2, height: 1 });
  // where its light will reach to
  for (let left = x - half + ((time >> 1) % 8); left < x + half - 3; left += 8) {
    fineRect(context, { x: left, y: floor - FLOOD_TALL, width: 3, height: PIXEL });
  }
}

const FLOODS = [
  [1, 0.4, deep],
  [0.86, 0.55, ember],
  [0.66, 0.72, light],
  [0.4, 0.86, glow],
  [0.18, 1, heart],
];

function drawFlood(painter, flood) {
  if (!isDown(flood)) {
    drawFilling(painter, flood);
    return;
  }

  const { context } = painter;
  const { x, floor, half, time } = flood;
  const share = columnShare(flood);
  for (const [tall, alpha, ink] of FLOODS) {
    context.globalAlpha = alpha * (0.4 + share * 0.6);
    context.fillStyle = ink;
    for (let left = x - half; left < x + half; left += STEP) {
      const lick = 0.78 + flicker(left | 0, time >> 1) * 0.3;
      const height = FLOOD_TALL * 1.15 * tall * share * lick;
      fineRect(context, { x: left, y: floor - height, width: STEP, height });
    }
  }

  context.globalAlpha = 1;
}

// it beats, and a ring runs out of it: this is the one thing of his to strike
function drawKnot(painter, { x, y, time }, sheets) {
  const { context } = painter;
  const out = (time % 28) / 28;
  context.globalAlpha = 1 - out;
  context.fillStyle = heart;
  const reach = 10 + 14 * out;
  fillRows(context, { x, y, rows: ringRows(reach, reach, 2) });
  context.globalAlpha = 1;
  const frame = time < 6 ? 0 : 1 + ((time >> 3) % 2);
  drawFxFrame(painter, sheets, { name: 'tyrantKnot', frame, x, y });
}

export const SIGNAL_TYRANT_DRAWERS = {
  tyrantBolt: drawBolt,
  tyrantBurst: drawBurst,
  tyrantWave: drawWave,
  tyrantColumn: drawColumn,
  tyrantFlood: drawFlood,
  tyrantKnot: drawKnot,
};

export const SIGNAL_TYRANT_MARKS = { tyrantColumn: columnMark };
