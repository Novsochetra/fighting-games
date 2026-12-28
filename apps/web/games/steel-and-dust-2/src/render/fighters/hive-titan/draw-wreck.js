import { HIVE_TITAN_COLORS } from '../../../art/hive-titan-colors.js';
import { QUARTER_TURNS } from '../../../sim/bosses/hive-titan/wreck.js';
import { drawFxFrame } from '../../fx/fx-sheets.js';
import { fineRect, flicker } from '../../fx/fine-pixels.js';

const SPARKS_EVERY = 74;
const SPARKS_LAST = 14;
const SPARKS = 5;
const [WHITE_HOT, HOT, COOL] = HIVE_TITAN_COLORS.breath;

function drawSparks(painter, { piece, x, y }, time) {
  const beat = time + piece * 29;
  const age = beat % SPARKS_EVERY;
  if (age >= SPARKS_LAST) {
    return;
  }

  const { context } = painter;
  const burst = Math.floor(beat / SPARKS_EVERY) * SPARKS + piece * 97;
  for (let i = 0; i < SPARKS; i++) {
    const way = flicker(burst + i, 1) - 0.5;
    const up = 0.6 + flicker(burst + i, 2);
    context.fillStyle = age < 4 ? WHITE_HOT : [HOT, COOL][i % 2];
    fineRect(context, {
      x: x + way * (4 + age * 2.2),
      y: y - 15 - up * age + age * age * 0.09,
      width: 0.5,
      height: i % 2 ? 1 : 0.5,
    });
  }
}

export function drawWreck(painter, { wreck, time }, sheets) {
  for (const part of wreck) {
    const { piece, turn, x, y, lies } = part;
    const frame = piece * QUARTER_TURNS + turn;
    drawFxFrame(painter, sheets, { name: 'hiveTitanWreck', frame, x, y: y + 1 });
    if (lies) {
      drawSparks(painter, part, time);
    }
  }
}
