import { trait } from './ambient/motion.js';
import { drawPlate } from './plate-picture.js';

const SALT = 53000;
// up by a half, held, and back by a half: seen far off through the rain, never a white blink
const TONES = [0.5, 0.5, 1, 1, 1, 1, 1, 1, 1, 1, 0.5, 0.5, 0.5];

// how far from the middle of its period one may come, so two are never much closer or further apart than a period
const STRAY = 0.27;

// how bright a storm far beyond the sky has it now (a plate's `lifts`: { period, strength }), once in every period
export function liftAt({ period, strength }, tick) {
  const turn = Math.floor(tick / period);
  const start = Math.floor((0.5 + STRAY * (trait(turn + SALT, 1) - 0.5)) * period);

  return strength * (TONES[tick - turn * period - start] ?? 0);
}

// the sky's own tones are added onto it once more, so the clouds' light grows and their dark stays
export function drawSkyLift(context, plate, { tick, ...where }) {
  const alpha = plate?.lifts ? liftAt(plate.lifts, tick) * (where.alpha ?? 1) : 0;
  if (alpha <= 0) {
    return;
  }

  context.globalCompositeOperation = 'lighter';
  drawPlate(context, plate, { ...where, alpha });
  context.globalCompositeOperation = 'source-over';
}
