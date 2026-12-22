import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../config.js';
import { drawFx } from './fx-sprite.js';
import { trait } from './motion.js';

const SALT = 31000;
// sheet lightning inside the cloud, tick by tick: on, off, then on again
const PATTERN = [1, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1];
// far off behind the rain (`soft`) it swells and dies away, with no tick of hard white
const SOFT = [
  0.2, 0.45, 0.75, 1, 0.85, 0.6, 0.4, 0.3, 0.4, 0.65, 0.8, 0.7, 0.55, 0.45, 0.36, 0.28, 0.21, 0.15,
  0.1, 0.06, 0.03,
];

// once a period, somewhere in its first half, so two flashes fall half a period to a period and a
// half apart; only one in so many of them may strike near (`every`), and what answers it alone waits
export function cloudFlashAt(effect, tick) {
  const period = Math.floor(tick / effect.period);
  if (period % (effect.every ?? 1) > 0) {
    return null;
  }

  const start = Math.floor(trait(period + SALT, 1) * (effect.period / 2));
  const age = tick - period * effect.period - start;
  const pattern = effect.soft ? SOFT : PATTERN;

  return age >= 0 && age < pattern.length
    ? { lit: pattern[age] > 0, age, strength: pattern[age] }
    : null;
}

// light flickering inside a storm cloud over a stretch of the sky (`x`, `y`, `width`, `height` on
// the screen), and a faint white over the whole screen: on its first tick, or as long as a soft one
// lasts
export function drawCloudFlash(painter, { effect, tick, colors, sprites = null }) {
  const flash = cloudFlashAt(effect, tick);
  if (!flash?.lit) {
    return;
  }

  const { x, y, width, height } = effect;
  const alpha = (effect.alpha ?? 0.35) * flash.strength;
  if (!drawFx(painter, sprites, effect.sprite ?? 'fx-cloud', { x, y, width, height, alpha })) {
    painter.use(colors.strike[1]).alpha(alpha / 3);
    painter.rect(x, y, width, height);
  }

  if (flash.age === 0 || effect.soft) {
    painter.use(colors.strike[0]).alpha((effect.wash ?? 0.04) * flash.strength);
    painter.rect(0, 0, VIEW_WIDTH, VIEW_HEIGHT);
  }

  painter.alpha(1);
}
