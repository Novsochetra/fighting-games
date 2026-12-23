import { AP_COLORS } from '../../art/ap-colors.js';
import { AP_LIGHTS, AP_WISPS } from '../../data/ap.js';
import { isDarting, isFlaring } from '../../sim/bosses/ap-times.js';
import { fillRows, fineLine, fineRect, inLight } from './fine-pixels.js';
import { drawGhostLight, drawHalo, drawPainted, drawRing, rowsOf } from './ghost-glow.js';

const FLAT = 0.2;
const BURST_FRAMES = 4;
const FALSE = { wide: 20, swells: 8 };

// where a wisp will burst: a ring that fills in as it comes
export function drawWispMark(painter, { to, time }) {
  const { context } = painter;
  const [wide, tall] = [AP_WISPS.burst, AP_WISPS.burst * FLAT];
  drawRing(context, { ...to, wide: wide + 1, tall: tall + 0.5, width: 2, color: AP_COLORS.under });

  const share = time / AP_WISPS.flight;
  context.globalAlpha = 0.6;
  context.fillStyle = AP_COLORS.jade;
  fillRows(context, { ...to, rows: rowsOf(wide * share, tall * share) });

  const isNear = share > 0.7 && (time >> 1) & 1;
  drawRing(context, {
    ...to,
    ...{ wide, tall, width: 2 },
    color: isNear ? AP_COLORS.white : AP_COLORS.pale,
  });
}

export function drawBurst(painter, { x, y, time }, { fx }) {
  const share = time / AP_WISPS.burstLife;
  const frame = Math.min(BURST_FRAMES - 1, Math.floor(share * BURST_FRAMES));
  const middle = { x, y: y - 9 };
  drawHalo(painter, { ...middle, wide: 28, alpha: 1 - share });
  if (!drawPainted(painter, fx, `ap-burst-${frame}`, middle)) {
    drawGhostLight(painter, { ...middle, wide: 16 * (1 - share) });
  }

  drawRing(painter.context, {
    ...{ x, y },
    wide: AP_WISPS.burst * (0.7 + 0.6 * share),
    tall: 3 + 2 * share,
    width: share < 0.4 ? 2 : 1,
    color: AP_COLORS.heart,
    alpha: 1 - share,
  });
}

function drawDartWay(context, { x, y, way, time }) {
  const bright = (time >> 1) & 1;
  for (let i = 4; i < 28; i += 2) {
    const at = { x: x + way.x * i * 4, y: y + way.y * i * 4 };
    context.fillStyle = AP_COLORS.under;
    fineRect(context, { x: at.x - 1, y: at.y - 1, width: 3, height: 3 });
    context.fillStyle = bright ? AP_COLORS.white : AP_COLORS.jade;
    fineRect(context, { ...at, width: 1, height: 1 });
  }
}

function drawComet(context, { x, y, way }) {
  inLight(context, () => {
    for (let i = 1; i <= 3; i++) {
      const back = AP_LIGHTS.dart * 3 * i;
      const from = { x: x - way.x * back, y: y - way.y * back };
      context.fillStyle = i === 1 ? AP_COLORS.pale : AP_COLORS.deep;
      context.globalAlpha = 0.6;
      fineLine(context, { from, to: { x, y }, width: 9 - i * 2 });
    }
  });
  context.globalAlpha = 1;
}

// a false light has no ribbon; before it flies at the hero it swells and marks its way
export function drawFalseLight(painter, light) {
  const { context } = painter;
  const { x, y, way, time } = light;
  const swells = isFlaring(light) ? FALSE.swells * (1 + ((time >> 2) & 1)) : 0;
  if (isDarting(light)) {
    drawComet(context, light);
  } else if (way) {
    drawDartWay(context, light);
  }

  drawGhostLight(painter, { x, y, wide: FALSE.wide + swells });
}
