import { VIEW_HEIGHT } from '../../../config.js';
import { CYCLE_WIDTH, scrollX, trait, wrapX } from './motion.js';

const SALT = 23000;
// a drop's streak falls this many pixels for every one the wind blows it along
const STEP = 3;
// a storm out of the right blows its rain a pixel to the left each step; one out of the left (`lean`
// over 0) to the right
const LEAN = -1;

function dropAt(i, { effect, tick, cameraX }) {
  const seed = i + SALT;
  const speed = effect.speed * (0.8 + trait(seed, 1) * 0.4);
  const fall = trait(seed, 2) * VIEW_HEIGHT + tick * speed;
  const blown = ((effect.lean ?? LEAN) * fall) / STEP;

  return {
    x: scrollX(trait(seed, 0) * CYCLE_WIDTH + blown, { cameraX, drift: effect.drift }),
    y: wrapX(fall, VIEW_HEIGHT + effect.length) - effect.length,
    near: trait(seed, 3) < 0.3,
  };
}

// a storm's rain may be heavier than a shower's (`alpha`, its nearer drops'), and thin out along the
// screen (`shareAt`, how much of a drop shows at a screen x)
export function drawRain(painter, { effect, tick, cameraX, colors, shareAt = () => 1 }) {
  const alpha = effect.alpha ?? 0.5;
  const lean = effect.lean ?? LEAN;
  painter.use(colors.rain);
  for (let i = 0; i < effect.count; i++) {
    const drop = dropAt(i, { effect, tick, cameraX });
    painter.alpha((drop.near ? alpha : alpha / 2) * shareAt(drop.x));
    for (let step = 0; step < effect.length; step += STEP) {
      const x = Math.round(drop.x + (lean * step) / STEP);
      painter.rect(x, Math.round(drop.y + step), 1, STEP);
    }
  }

  painter.alpha(1);
}
