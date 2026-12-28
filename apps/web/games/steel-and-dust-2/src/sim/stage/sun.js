import { lerp, shareOver, smoothstep } from '../../lib/math.js';

// where the sun of an eclipse road stands is told in phases: 0 whole, 1 gone behind the moon, 2 whole
// again, the moon on its other side. The road itself takes it from 0 to 1 as the heroes walk; from here a
// boss moves it on its own

// the steps of light a fight for the sun goes through, the darkest first: gone, the last bead of it, a
// thread, a crescent, half
export const SUN_STEPS = [1, 0.97, 0.92, 0.8, 0.6];
const STEP_TICKS = 40;

// the sun is gone where a fight for it begins
export function moveSun(game, to, ticks = STEP_TICKS) {
  const from = sunMoved(game) ?? SUN_STEPS[0];
  game.stage.sun = { from, to, at: game.tickCount, ticks };
}

export const setSunStep = (game, step) => moveSun(game, SUN_STEPS[step]);

export const flareSun = (game) => (game.stage.sunFlareAt = game.tickCount);

export const bringBackSun = (game) => (game.stage.sunBackAt ??= game.tickCount);

// where a boss has moved the sun, or null while the road alone moves it
export function sunMoved(game) {
  const { sun } = game.stage ?? {};
  if (!sun) {
    return null;
  }

  const share = sun.ticks ? shareOver([sun.at, sun.at + sun.ticks], game.tickCount) : 1;

  return lerp(sun.from, sun.to, smoothstep(share));
}
