import { drawDisc } from './disc.js';
import { shiftRows } from './shift-rows.js';

// [radius, which color, alpha]; the halos stack, so the light steps up toward the flame
const HALOS = [
  [15, 2, 0.07],
  [9, 1, 0.09],
  [4, 0, 0.14],
];
const FLAME_HEIGHT = 9;
const FLAME_HALF = 3;
const LICK_RATE = 0.21;
const DRAFT_RATE = 0.067;
const LICK_ROWS = 0.7;
const FLICKER_STEPS = 4;

export function lampFlicker(index, tick) {
  const phase = index * 2.7;
  const wave =
    Math.sin(tick * 0.13 + phase) * 0.5 +
    Math.sin(tick * 0.047 + phase * 1.9) * 0.3 +
    Math.sin(tick * 0.31 + phase * 0.6) * 0.2;

  return Math.round((0.5 + 0.5 * wave) * FLICKER_STEPS) / FLICKER_STEPS;
}

export function flameOffset(lamp, index, { y, tick }) {
  const rise = (lamp.y - y) / FLAME_HEIGHT;
  const lick =
    Math.sin(tick * LICK_RATE + index * 2.1 - y * LICK_ROWS) +
    Math.sin(tick * DRAFT_RATE + index) * 0.6;

  return Math.round(lick * rise) || 0;
}

function drawHalos(painter, { x, y }, { flicker, colors }) {
  painter.context.globalCompositeOperation = 'lighter';
  for (const [radius, colorIndex, alpha] of HALOS) {
    painter.use(colors.lamp[colorIndex]).alpha(alpha * (0.5 + flicker * 0.5));
    drawDisc(painter, { x, y: y - 3, radius: radius + Math.round(flicker * 2) });
  }

  painter.context.globalCompositeOperation = 'source-over';
  painter.alpha(1);
}

// a lamp is placed by the foot of its painted flame
export function drawLamps(painter, { effect, tick, colors, painting }) {
  effect.lamps.forEach((lamp, index) => {
    const area = {
      left: lamp.x - FLAME_HALF,
      right: lamp.x + FLAME_HALF + 1,
      top: lamp.y - FLAME_HEIGHT,
      bottom: lamp.y,
    };
    const offsetAt = (y) => flameOffset(lamp, index, { y, tick });
    shiftRows(painter.context, { painting, area, offsetAt });
    drawHalos(painter, lamp, { flicker: lampFlicker(index, tick), colors });
  });
}
