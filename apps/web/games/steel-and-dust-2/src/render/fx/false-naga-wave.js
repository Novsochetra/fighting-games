import { FX_SPRITES } from '../../data/fx-sprites.js';
import { WAVE_BREAKS } from '../../sim/hazards/false-naga-wave.js';
import { drawPuddle } from './false-naga-tell.js';
import { drawFxFrame } from './fx-sheets.js';

// the wave leaves the stones wet behind it, and they dry one place after another
const WETS = { every: 24, lasts: 34, speed: 2.5 };

function drawWetBehind(painter, wave, sheets) {
  const { x, y, direction, time } = wave;
  const gone = (wave.breakAt ?? time) * WETS.speed;
  const start = x - direction * gone;
  for (let along = 0; along < gone - WETS.every; along += WETS.every) {
    if (time - along / WETS.speed < WETS.lasts) {
      const facing = along % (WETS.every * 2) ? 1 : -1;
      drawPuddle(painter, sheets, { x: start + direction * along, y, facing });
    }
  }
}

function drawFoot(painter, { x, y, time, direction }, sheets) {
  const { frames, ticks } = FX_SPRITES.falseNagaFoam;
  const frame = frames / 2 + (Math.floor(time / ticks) % (frames / 2));
  drawFxFrame(painter, sheets, {
    name: 'falseNagaFoam',
    frame,
    x: Math.round(x) - direction * 12,
    y: y + 3,
  });
}

function drawRoller(painter, { x, y, time, direction }, { sheets, low }) {
  const { frames, ticks } = FX_SPRITES.falseNagaWave;
  const { context } = painter;
  context.save();
  context.beginPath();
  context.rect(Math.round(x) - 60, y - 60, 120, 63);
  context.clip();
  drawFxFrame(painter, sheets, {
    name: 'falseNagaWave',
    frame: Math.floor(time / ticks) % frames,
    x: Math.round(x),
    y: y + 1 + Math.round(low),
    facing: direction,
  });
  context.restore();
}

export function drawFalseNagaWave(painter, wave, sheets) {
  const { time, breakAt } = wave;
  const gone = breakAt === null ? 0 : (time - breakAt) / WAVE_BREAKS;
  drawWetBehind(painter, wave, sheets);
  drawRoller(painter, wave, { sheets, low: Math.max(0, 8 - time) * 1.5 + gone * 14 });
  if (gone < 1) {
    drawFoot(painter, wave, sheets);
  }
}
