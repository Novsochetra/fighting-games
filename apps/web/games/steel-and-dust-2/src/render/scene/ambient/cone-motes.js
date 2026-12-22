import { TAU, isOnScreen, trait, wrapX } from './motion.js';

const SALT = 23000;

export function coneMoteAt(cone, { i, tick, cameraX }) {
  const seed = SALT + cone.x * 31 + i;
  const span = cone.bottom - cone.top;
  const sink = 0.03 + trait(seed, 1) * 0.05;
  const depth = wrapX(trait(seed, 2) * span + tick * sink, span);
  const share = depth / span;
  // the cone narrows toward the hole it falls from, so a mote high up keeps near its middle
  const half = (cone.width / 2) * (0.3 + 0.7 * share);
  const sway = Math.sin(tick * (0.008 + trait(seed, 3) * 0.01) + trait(seed, 4) * TAU) * 0.25;
  const across = (trait(seed, 0) * 1.4 - 0.7 + sway) * half;

  return {
    x: Math.round(cone.x - cameraX + across),
    y: Math.round(cone.top + depth),
    glow: 0.5 + 0.5 * Math.sin(tick * (0.02 + trait(seed, 5) * 0.04) + trait(seed, 6) * TAU),
  };
}

export function drawConeMotes(painter, { effect, tick, cameraX, colors }) {
  painter.use(colors.mote);
  for (const cone of effect.cones) {
    for (let i = 0; i < (effect.count ?? 9); i++) {
      const mote = coneMoteAt(cone, { i, tick, cameraX });
      if (mote.glow > 0.15 && isOnScreen(mote.x, mote.y, 1)) {
        painter.alpha(0.25 + mote.glow * 0.6).rect(mote.x, mote.y, 1, 1);
      }
    }
  }

  painter.alpha(1);
}
