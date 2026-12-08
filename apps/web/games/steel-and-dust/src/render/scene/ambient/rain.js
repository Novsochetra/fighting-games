import { VIEW_HEIGHT } from '../../../config.js';
import { CYCLE_WIDTH, scrollX, trait, wrapX } from './motion.js';

const SALT = 23000;
// a drop's streak falls this many pixels for every one the wind blows it along
const STEP = 3;

function dropAt(i, { effect, tick, cameraX }) {
  const seed = i + SALT;
  const speed = effect.speed * (0.8 + trait(seed, 1) * 0.4);
  const fall = trait(seed, 2) * VIEW_HEIGHT + tick * speed;

  return {
    x: scrollX(trait(seed, 0) * CYCLE_WIDTH - fall / STEP, { cameraX, drift: effect.drift }),
    y: wrapX(fall, VIEW_HEIGHT + effect.length) - effect.length,
    near: trait(seed, 3) < 0.3,
  };
}

// a storm's rain may be heavier than a shower's (`alpha`, its nearer drops')
export function drawRain(painter, { effect, tick, cameraX, colors }) {
  const alpha = effect.alpha ?? 0.5;
  painter.use(colors.rain);
  for (let i = 0; i < effect.count; i++) {
    const drop = dropAt(i, { effect, tick, cameraX });
    painter.alpha(drop.near ? alpha : alpha / 2);
    for (let step = 0; step < effect.length; step += STEP) {
      painter.rect(Math.round(drop.x - step / STEP), Math.round(drop.y + step), 1, STEP);
    }
  }

  painter.alpha(1);
}
