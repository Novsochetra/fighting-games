import { BREAKSPIN_HEAVY_ART } from '../../art/heavy-fx/breakspin.js';
import { HOLD_TICKS, RUN_IN_TICKS, runInLeft } from '../../sim/summons/fire-shadows.js';
import { heroSheetFor } from '../fighters/hero-sheets.js';
import { drawHeroFrame } from '../fighters/hero-sprites.js';

const { shadows: PAINTS, shadowRim } = BREAKSPIN_HEAVY_ART;
// half a world px is one pixel of the hero's sprite: a one-pixel rim of light all round
const RIM = [
  [-0.5, 0],
  [0.5, 0],
  [0, -0.5],
  [0, 0.5],
];
const SOLID = 0.95;
// it is solid for all but the first and last few ticks: half-lit fire looks brown on a dark road
const FADE_TICKS = 3;

export function shadowAlpha({ time, strikeAt }) {
  const left = strikeAt - time;
  if (left > RUN_IN_TICKS) {
    return 0;
  }

  const coming = (RUN_IN_TICKS + 1 - left) / FADE_TICKS;
  const going = (HOLD_TICKS + left) / FADE_TICKS;

  return SOLID * Math.max(0, Math.min(1, coming, going));
}

export function shadowFrame({ time, strikeAt, sprite: [strip, strike] }) {
  return [strip, time < strikeAt - 1 ? Math.max(0, strike - 1) : strike];
}

function drawFireShadow(painter, sheet, shadow) {
  const at = {
    frame: shadowFrame(shadow),
    x: shadow.x - shadow.direction * runInLeft(shadow),
    y: shadow.y,
    facing: shadow.direction,
  };
  const alpha = shadowAlpha(shadow);
  painter.alpha(alpha * 0.7);
  for (const [dx, dy] of RIM) {
    drawHeroFrame(painter, sheet, { ...at, x: at.x + dx, y: at.y + dy, tint: shadowRim });
  }

  painter.alpha(alpha);
  drawHeroFrame(painter, sheet, { ...at, tint: PAINTS[shadow.paint % PAINTS.length] });
  painter.alpha(1);
}

export function drawFireShadows(painter, { summons, view }) {
  for (const summon of summons) {
    if (summon.kind === 'fireShadow') {
      drawFireShadow(painter, heroSheetFor(view, summon.hero), summon);
    }
  }
}
