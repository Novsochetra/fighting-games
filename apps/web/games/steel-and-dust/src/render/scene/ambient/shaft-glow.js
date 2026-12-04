import { GROUND_Y } from '../../../config.js';
import { fillClipped, trait, wrapX } from './motion.js';

// a shaft of light added onto what it crosses (`fade`: its strength at the top and at its foot),
// its edges a column softer than its core, breathing over a few seconds, with `motes` drifting
// down through it; one that lands on a floor (`floor`, the row it lands on) ends there in a pool
const EDGE = 0.45;
const SALT = 7100;
const BREATH = 0.25;
const BREATH_RATE = (Math.PI * 2) / 180;
const POOL = 1.6;

function drawRun(painter, { left, width, top, height, strength }) {
  painter.alpha(strength * EDGE);
  fillClipped(painter, { x: left - 1, y: top, width: 1, height });
  fillClipped(painter, { x: left + width, y: top, width: 1, height });

  painter.alpha(strength);
  fillClipped(painter, { x: left, y: top, width, height });
}

function drawGlowingShaft(painter, { left, width, slope, fade, pulse, floor }) {
  const [high, low] = fade;
  let runTop = 0;
  let runShift = 0;
  for (let y = 1; y <= floor; y++) {
    const shift = Math.round(y * slope);
    if (shift !== runShift || y === floor || y - runTop >= 12) {
      const share = (runTop + y) / 2 / floor;
      const strength = (high + (low - high) * share) * pulse;
      drawRun(painter, { left: left + runShift, width, top: runTop, height: y - runTop, strength });
      runTop = y;
      runShift = shift;
    }
  }
}

// the pool of light where the shaft lands, wider than its foot and softer at its ends
function drawPool(painter, { left, width, slope, floor, strength }) {
  const foot = left + Math.round(floor * slope);

  painter.alpha(strength * POOL);
  fillClipped(painter, { x: foot - 2, y: floor - 2, width: width + 4, height: 3 });

  painter.alpha(strength);
  fillClipped(painter, { x: foot - 8, y: floor - 1, width: width + 16, height: 2 });
}

function drawShaftMotes(painter, { left, width, slope, count, tick, seed, floor }) {
  for (let i = 0; i < count; i++) {
    const speed = 0.15 + trait(seed + i, 2) * 0.2;
    const y = wrapX(trait(seed + i, 1) * floor + tick * speed, floor);
    const x = left + Math.round(y * slope + trait(seed + i, 3) * width);
    const size = trait(seed + i, 4) < 0.4 ? 2 : 1;

    painter.alpha(0.35 + 0.5 * Math.abs(Math.sin(tick * 0.05 + i)));
    fillClipped(painter, { x, y: Math.round(y), width: size, height: size });
  }
}

export function drawGlowShaft(painter, { shaft, effect, tick, colors, index }) {
  const { context } = painter;
  context.save();
  context.globalCompositeOperation = 'lighter';

  const slope = effect.slope ?? 0;
  const floor = shaft.floor ?? GROUND_Y;
  const pulse = 1 + BREATH * Math.sin(tick * BREATH_RATE + index * 1.9);
  painter.use(colors.shaft);
  drawGlowingShaft(painter, { ...shaft, slope, fade: effect.fade, pulse, floor });
  if (shaft.floor !== undefined) {
    drawPool(painter, { ...shaft, slope, floor, strength: effect.fade[1] * pulse });
  }

  if (effect.motes && colors.mote) {
    painter.use(colors.mote);
    const motes = { ...shaft, slope, count: effect.motes, tick, floor };
    drawShaftMotes(painter, { ...motes, seed: SALT + index * 31 });
  }

  context.restore();
  painter.alpha(1);
}
