import { AP_COLORS } from '../../art/ap-colors.js';
import { AP_BEAD, AP_END } from '../../data/ap.js';
import { clamp } from '../../lib/math.js';
import { PIXEL, fineRect, inLight } from '../fx/fine-pixels.js';
import { drawHalo, drawHeart } from '../fx/ghost-glow.js';

const SPARKS = 7;
const HEART = 3;

function lightOf({ phase, time }) {
  if (phase === 'rest') {
    return clamp(1 - time / AP_BEAD.goesIn, 0, 1);
  }

  return phase === 'drift' ? 1 : 0;
}

function drawTrail(context, boss, { tick, light }) {
  inLight(context, () => {
    for (let i = 1; i <= SPARKS; i++) {
      const age = ((tick + i * 9) % 60) / 60;
      const x = boss.x - (boss.yielding.to.x > boss.yielding.from.x ? 1 : -1) * (i * 3 + age * 4);
      const y = boss.y + Math.sin(i * 1.7 + tick * 0.05) * 3 + age * 6;
      context.globalAlpha = (1 - age) * 0.8 * light;
      context.fillStyle = i % 2 ? AP_COLORS.warm : AP_COLORS.warmHeart;
      fineRect(context, { x, y, width: PIXEL * 2, height: PIXEL * 2 });
    }
  });
  context.globalAlpha = 1;
}

const isInStrip = ({ phase, time }) => phase === 'shrink' && time >= AP_END.shrink - AP_BEAD.shows;

// the hot heart of it, from the frame of her strip on that shows her as a bead
export function drawBeadHeart(painter, { x, y, yielding }) {
  const size = isInStrip(yielding) ? HEART : Math.ceil(HEART * lightOf(yielding));
  if (size > 0) {
    drawHeart(painter.context, { x, y, size, color: AP_COLORS.warmHeart });
  }
}

// the last of her light, warm as a lamp, on its way home: the glow behind the bead and what it leaves
export function drawBeadBehind(painter, boss, tick) {
  const { x, y, yielding } = boss;
  const light = lightOf(yielding);
  if (light === 0) {
    return;
  }

  drawTrail(painter.context, boss, { tick, light });
  const wide = AP_BEAD.wide + ((tick >> 4) & 1);
  drawHalo(painter, { x, y, wide, alpha: light, hue: 'warm' });

  // once she is home there is nothing of her to draw, and so nothing that would lay its heart over her
  if (yielding.phase === 'rest') {
    drawBeadHeart(painter, boss);
  }
}
