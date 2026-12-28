import { TAU, trait } from './motion.js';
import { drawStanding } from './bc-draw.js';

const SALT = 61000;
// those of a swarm that blink together do so this often and stay lit this long
const BEAT = { every: 110, lit: 34, rise: 8 };

// 0 dark, up to 1 at its brightest: alone each pulses in its own time, `sync` ones all at once
export function glowOf(seed, tick, sync) {
  const every = sync ? BEAT.every : 90 + Math.floor(trait(seed, 7) * 120);
  const lit = sync ? BEAT.lit : 30 + Math.floor(trait(seed, 8) * 40);
  const age = (tick + (sync ? 0 : Math.floor(trait(seed, 9) * every))) % every;

  return age < lit ? Math.min(1, age / BEAT.rise, (lit - age) / BEAT.rise) : 0;
}

export function fireflyAt({ x, y, rx, ry }, seed, tick) {
  const wander = (slot, rate, reach) =>
    Math.sin(tick * (rate + trait(seed, slot) * rate) + trait(seed, slot + 1) * TAU) * reach;

  return {
    x: x + (trait(seed, 1) - 0.5) * rx + wander(2, 0.004, rx / 2) + wander(4, 0.017, 3),
    y: y + (trait(seed, 3) - 0.5) * ry + wander(5, 0.006, ry / 2) + wander(10, 0.023, 2),
  };
}

function drawSwarm(painter, { swarm, index }, { effect, tick, sprites, shift }) {
  const [ember, soft, bright] = effect.frames;
  for (let i = 0; i < swarm.count; i++) {
    const seed = SALT + index * 97 + i;
    const at = fireflyAt(swarm, seed, tick);
    const glow = glowOf(seed, tick, i < (swarm.sync ?? 0));
    const name = (glow > 0.75 && bright) || (glow > 0.2 && soft) || ember;
    const alpha = name === ember ? 0.55 : 1;
    drawStanding(painter, sprites, name, { x: at.x - shift, foot: at.y, blend: 'lighter', alpha });
  }
}

export function drawBcFireflies(painter, { effect, tick, cameraX, sprites }) {
  const shift = cameraX * (effect.parallax ?? 1);
  const look = { effect, tick, sprites, shift };

  effect.swarms.forEach((swarm, index) => drawSwarm(painter, { swarm, index }, look));
}
