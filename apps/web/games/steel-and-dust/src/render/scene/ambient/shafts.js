import { GROUND_Y } from '../../../config.js';
import { fillClipped, scrollX } from './motion.js';
import { drawGlowShaft } from './shaft-glow.js';

// rows that share a shear offset merge into one rect, so a shaft costs ~GROUND_Y * slope calls
function drawShaft(painter, { left, width, slope }) {
  let runTop = 0;
  let runShift = 0;
  for (let y = 1; y <= GROUND_Y; y++) {
    const shift = Math.round(y * slope);
    if (shift !== runShift || y === GROUND_Y) {
      fillClipped(painter, { x: left + runShift, y: runTop, width, height: y - runTop });
      runTop = y;
      runShift = shift;
    }
  }
}

// a plain shaft breathes between four and ten parts in a hundred of cover, or up to its road's own
// `alpha` (and down to two fifths of it), which a hazy road sets higher so its shafts read at all
function breathOf(effect) {
  const peak = effect.alpha;

  return peak ? [peak * 0.7, peak * 0.3] : [0.07, 0.03];
}

export function drawShafts(painter, { effect, tick, cameraX, colors }) {
  const slope = effect.slope ?? 0;
  painter.use(colors.shaft);
  effect.shafts.forEach((shaft, index) => {
    const reach = shaft.width + Math.ceil(Math.abs(slope) * GROUND_Y);
    // a shaft that belongs to the world (`world`) stands on its spot of the road and never wraps
    const left = effect.world
      ? Math.round(shaft.x - cameraX)
      : Math.round(scrollX(shaft.x, { cameraX, drift: effect.drift, margin: reach }));
    if (effect.fade) {
      const glow = { left, width: shaft.width, floor: shaft.floor };
      drawGlowShaft(painter, { shaft: glow, effect, tick, colors, index });
      painter.use(colors.shaft);

      return;
    }

    const [base, swing] = breathOf(effect);
    painter.alpha(base + swing * Math.sin(tick * 0.012 + index * 1.9));
    drawShaft(painter, { left, width: shaft.width, slope });
  });
  painter.alpha(1);
}
