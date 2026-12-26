import { VIEW_HEIGHT } from '../../../config.js';
import { WATERLINE } from '../../../data/gallop-scenery.js';
import { drawGear } from '../../fighters/loose-gear.js';

// how far under the waterline the foot of a floating board lies, how much of what is under it shows, and
// how it rises and sinks on the swell
const AFLOAT = { deep: 3, under: 0.35, rate: 0.09 };
const REACH = 60;

function drawPart(painter, { from, to, alpha }, { gear, sheets, y }) {
  const { context } = painter;
  const whole = context.globalAlpha;
  context.save();
  context.beginPath();
  context.rect(gear.x - REACH, from, REACH * 2, to - from);
  context.clip();
  context.globalAlpha = whole * alpha;
  drawGear(painter, sheets, { ...gear, y });
  context.restore();
}

export function drawAfloat(painter, { effects, enemySheets, tick }) {
  for (const gear of effects.filter(({ afloat }) => afloat)) {
    const y = WATERLINE + AFLOAT.deep + Math.round(Math.sin(tick * AFLOAT.rate + gear.vx) * 0.6);
    const look = { gear, sheets: enemySheets, y };
    drawPart(painter, { from: 0, to: WATERLINE, alpha: 1 }, look);
    drawPart(painter, { from: WATERLINE, to: VIEW_HEIGHT, alpha: AFLOAT.under }, look);
  }
}
