import { PAINTED_THEMES } from '../../art/painted-themes/index.js';
import { VIEW_WIDTH } from '../../config.js';
import { drawPlate } from './plate-picture.js';

const STEPS = 8;
const BAND = 8;

const inSteps = (share) => Math.floor(share * STEPS) / STEPS;

// the nearer the water the stronger, band under band. It is laid on as a tint: a warm light added onto a blue sky
// turns it white
export function lightBands({ rows: [top, bottom], alpha }) {
  const count = Math.ceil((bottom - top) / BAND);

  return Array.from({ length: count }, (_, i) => ({
    y: top + i * BAND,
    height: Math.min(BAND, bottom - top - i * BAND),
    alpha: alpha * ((i + 1) / count) ** 2,
  }));
}

function drawLowLight(context, { light, color, share }) {
  context.fillStyle = color;
  for (const { y, height, alpha } of lightBands(light)) {
    context.globalAlpha = alpha * share;
    context.fillRect(0, y, VIEW_WIDTH, height);
  }

  context.globalAlpha = 1;
}

// a storm over at its boss's end (a daybreak's `clearsUp` and `lowLight`): the sky's own tones are added onto it, so
// its clouds grow light, and the first light lies low on it, behind all that stands before it
export function drawFirstLight(context, { daybreak, plate, theme, share, where }) {
  const shown = inSteps(share);
  if (shown <= 0) {
    return;
  }

  if (daybreak.clearsUp) {
    context.globalCompositeOperation = 'lighter';
    drawPlate(context, plate, { ...where, alpha: daybreak.clearsUp * shown });
    context.globalCompositeOperation = 'source-over';
  }

  if (daybreak.lowLight) {
    const { lowLight: light } = daybreak;
    drawLowLight(context, { light, color: PAINTED_THEMES[theme].grade[light.color], share: shown });
  }
}
