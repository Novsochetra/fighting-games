import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../config.js';
import { drawFx } from './fx-sprite.js';
import { trait } from './motion.js';

const SALT = 31000;
// sheet lightning inside the cloud, tick by tick: on, off, then on again
const PATTERN = [1, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1];

// once a period, somewhere in its first half, so two flashes fall half a period to a period and a
// half apart
export function cloudFlashAt(effect, tick) {
  const period = Math.floor(tick / effect.period);
  const start = Math.floor(trait(period + SALT, 1) * (effect.period / 2));
  const age = tick - period * effect.period - start;

  return age >= 0 && age < PATTERN.length ? { lit: PATTERN[age] === 1, age } : null;
}

// light flickering inside a storm cloud over a stretch of the sky (`x`, `y`, `width`, `height` on
// the screen), and on its first tick a faint white over the whole screen
export function drawCloudFlash(painter, { effect, tick, colors, sprites = null }) {
  const flash = cloudFlashAt(effect, tick);
  if (!flash?.lit) {
    return;
  }

  const { x, y, width, height } = effect;
  const alpha = effect.alpha ?? 0.35;
  if (!drawFx(painter, sprites, 'fx-cloud', { x, y, width, height, alpha })) {
    painter.use(colors.strike[1]).alpha(alpha / 3);
    painter.rect(x, y, width, height);
  }

  if (flash.age === 0) {
    painter.use(colors.strike[0]).alpha(effect.wash ?? 0.04);
    painter.rect(0, 0, VIEW_WIDTH, VIEW_HEIGHT);
  }

  painter.alpha(1);
}
