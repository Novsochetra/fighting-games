import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { HIVE_TITAN_COLORS } from '../../art/hive-titan-colors.js';
import { FX_SPRITES } from '../../data/fx-sprites.js';
import { STONE_FLIES, hasBurst } from '../../sim/hazards/dusk-stones.js';
import { WAVE_RISES, WAVE_SINKS } from '../../sim/hazards/hive-titan-waves.js';
import { ellipseRows, fillRows, fineRect, flicker } from './fine-pixels.js';
import { drawFxFrame } from './fx-sheets.js';

const MARK_HALF = 17;
const RUNS = [1, 2, 3];
const EMBERS = 12;

function waveFrame({ time, sinksAt }) {
  if (time < WAVE_RISES) {
    return 0;
  }

  if (time < sinksAt) {
    return RUNS[Math.floor(time / FX_SPRITES.hiveTitanWave.ticks) % RUNS.length];
  }

  return time < sinksAt + WAVE_SINKS / 2 ? 4 : 5;
}

export function drawDustWave(painter, wave, sheets) {
  const { x, y, direction: facing } = wave;
  drawFxFrame(painter, sheets, { name: 'hiveTitanWave', frame: waveFrame(wave), x, y, facing });
}

function drawEmbers(painter, { x, y, vy, direction, speed, time }) {
  const { context } = painter;
  for (let i = 1; i <= EMBERS; i++) {
    const wide = i < 5 ? 2.5 : 1.5;
    const wander = (seed) => (flicker(seed + i, time >> 1) - 0.5) * (5 + i * 0.6);
    painter.alpha(1 - i / (EMBERS + 2));
    context.fillStyle = HIVE_TITAN_COLORS.ring[i < 4 ? 2 : 1];
    fineRect(context, {
      x: x - direction * speed * (i + 3) * 2 + wander(3),
      y: y - vy * (i + 3) * 2 + wander(50),
      width: wide,
      height: wide,
    });
  }

  painter.alpha(1);
}

export function drawDuskStone(painter, stone, sheets) {
  if (hasBurst(stone)) {
    return;
  }

  drawEmbers(painter, stone);
  const { frames, ticks } = FX_SPRITES.hiveTitanOrb;
  const { x, y, direction } = stone;
  const frame = Math.floor(stone.time / ticks) % frames;
  drawFxFrame(painter, sheets, { name: 'hiveTitanOrb', frame, x, y, facing: direction });
}

export function drawDuskMark(painter, stone) {
  if (hasBurst(stone)) {
    return;
  }

  const { context } = painter;
  const { to: x, floor, time } = stone;
  const share = time / STONE_FLIES;
  const bar = { x: x - MARK_HALF, y: floor - 0.5, width: MARK_HALF * 2 };

  painter.alpha(0.42 + 0.5 * share * ((time >> 2) & 1 ? 1 : 0.5));
  context.fillStyle = COLORS.red;
  fineRect(context, { ...bar, height: 5 });
  context.fillStyle = FX_COLORS.dangerLight;
  fineRect(context, { ...bar, height: 1 });

  painter.alpha(0.25 + 0.4 * share);
  context.fillStyle = HIVE_TITAN_COLORS.shade;
  fillRows(context, { x, y: floor + 1, rows: ellipseRows(6 + (1 - share) * 12, 1.5) });
  painter.alpha(1);
}
