import { AP_COLORS } from '../../art/ap-colors.js';
import { AP_LASH, AP_POINTS } from '../../data/ap.js';
import { nextLash } from '../../sim/bosses/ap-lash.js';
import { bodyPoint } from '../../sim/fighters/body-point.js';
import { PIXEL, fineRect } from '../fx/fine-pixels.js';
import { drawText } from '../text/draw-text.js';
import { drawWay } from './ap-way.js';

const CRY = 14;
const CALLS = new Set(['swoop', 'lash', 'wisps', 'kindle', 'stones']);
// the level of her hair's sweep: streaks at [rise over the band's foot, how fast, how long]
const STREAKS = [
  [0, 2.2, 15],
  [5, 3.1, 11],
  [10, 2.6, 18],
  [15, 2, 13],
];
const GAP = 30;
// how tall a streak is from its tail to its head
const TAPER = [PIXEL, 1, 1.5, 2];

const isShowing = ({ state, move }) => state === 'attack' && Boolean(move?.beats);

// every blow of hers starts with this over her head, as every raider's does, but never in red
function drawCry(painter, boss, tick) {
  const { x, y } = bodyPoint(boss, AP_POINTS.crown);
  const color = (tick >> 1) & 1 ? AP_COLORS.white : AP_COLORS.jade;
  drawText(painter, '!', { x, y: y - 12, color, scale: 2, align: 'center' });
}

// a run of her light, pale at its head and gone to jade at its tail
function drawStreak(context, { x, y, direction, start, end }) {
  const { motes } = AP_COLORS;
  const part = (end - start) / motes.length;
  motes.forEach((color, i) => {
    const from = start + i * part;
    const left = direction > 0 ? x + from : x - from - part;
    context.fillStyle = color;
    fineRect(context, { x: left, y, width: part, height: TAPER[i] });
  });
}

function drawStreaks(context, boss, { y, direction, reach }) {
  for (const [rise, pace, long] of STREAKS) {
    const run = (boss.moveTime * pace) % GAP;
    for (let from = run - GAP; from < reach; from += GAP) {
      const [start, end] = [Math.max(0, from), Math.min(reach, from + long)];
      if (end > start) {
        drawStreak(context, { x: boss.x, y: y - rise, direction, start, end });
      }
    }
  }
}

// the level of her hair's sweep runs out across the court at a hero's waist, as far as it will reach
function drawSweep(context, boss, tick) {
  const { move, moveTime, ai } = boss;
  const at = nextLash(move, moveTime);
  if (!ai.lash || at === null || at - moveTime > AP_LASH.shown) {
    return;
  }

  const { y, direction, reach } = ai.lash;
  const [top, bottom] = AP_LASH.band;
  const share = 1 - (at - moveTime) / AP_LASH.shown;
  context.globalAlpha = 0.7 + 0.3 * share;
  drawStreaks(context, boss, { y: y - bottom, direction, reach });

  const end = boss.x + direction * reach;
  const isNear = at - moveTime < AP_LASH.lock && (tick >> 1) & 1;
  context.fillStyle = AP_COLORS.under;
  fineRect(context, { x: end - 1.5, y: y - top - 1, width: 3, height: top - bottom + 2 });
  context.fillStyle = isNear ? AP_COLORS.white : AP_COLORS.jade;
  fineRect(context, { x: end - PIXEL, y: y - top, width: 1, height: top - bottom });
}

const TELLS = { swoop: drawWay, lash: drawSweep };

export function drawApTells(painter, { boss, tick }) {
  if (!isShowing(boss)) {
    return;
  }

  TELLS[boss.move.beats]?.(painter.context, boss, tick);
  painter.context.globalAlpha = 1;
  if (CALLS.has(boss.move.beats) && boss.moveTime < CRY) {
    drawCry(painter, boss, tick);
  }
}
