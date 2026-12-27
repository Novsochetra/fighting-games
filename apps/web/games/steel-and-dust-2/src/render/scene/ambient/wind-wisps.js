import { clamp } from '../../../lib/math.js';
import { CYCLE_WIDTH, TAU, scrollX, trait } from './motion.js';
import { drawWindWisp } from './wind-wisp.js';

const SALT = 23000;
const SHORTEST = 9;
// the wind breathes: it freshens and lies down again over some seconds, and some wisps blow only as it freshens
const BREATHS = [0.0116, 0.0193];
const LEAST = 0.34;
const COMES_OVER = 0.22;

const breathAt = (tick) =>
  0.5 + 0.28 * Math.sin(tick * BREATHS[0]) + 0.22 * Math.sin(tick * BREATHS[1] + 2);

// a wisp of the wind: where it is, how it waves, and how much of its length is drawn out (`share`)
function wispAt(i, { effect, tick, cameraX, share }) {
  const seed = i + SALT;
  const whole = effect.length * (0.55 + 0.45 * trait(seed, 3));
  const speed = effect.speed * (0.7 + 0.6 * trait(seed, 2));
  const base = trait(seed, 0) * CYCLE_WIDTH - tick * speed;
  const sway = Math.sin(tick * 0.03 + trait(seed, 5) * TAU) * 2;

  return {
    x: Math.round(scrollX(base, { cameraX, drift: effect.drift, margin: effect.length })),
    y: Math.round(effect.top + trait(seed, 4) * (effect.bottom - effect.top) + sway),
    length: Math.round(whole * share),
    bend: 1.6 + trait(seed, 1) * (effect.bends - 1.6),
    phase: trait(seed, 6) * TAU + tick * 0.02,
    isDeep: trait(seed, 7) > 0.55,
  };
}

export function drawWindWisps(painter, { effect, tick, cameraX, colors }) {
  const [bright, middle] = colors.windWisps;
  const blows = LEAST + (1 - LEAST) * breathAt(tick);
  painter.alpha(1);
  for (let i = 0; i < effect.count; i++) {
    const calm = trait(i + SALT, 8) * 0.9;
    const share = clamp((blows - calm) / COMES_OVER, 0, 1);
    const wisp = wispAt(i, { effect, tick, cameraX, share });
    if (wisp.length >= SHORTEST) {
      drawWindWisp(painter, wisp, [bright, middle]);
    }
  }
}
