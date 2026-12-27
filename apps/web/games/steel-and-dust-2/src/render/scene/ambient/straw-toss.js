import { trait } from './motion.js';

const SALT = 5200;
const STRAWS = 9;
const TOSS_TICKS = 13;
const GRAVITY = 0.11;

// each straw lies aslant, and turns over as it falls
const SLANTS = [
  [0, 0, 1],
  [0, 1, 1],
  [1, 0, 0],
];

function strawAt(i, { x, top }, ready) {
  const age = (ready + trait(i + SALT, 0) * TOSS_TICKS) % TOSS_TICKS;
  const toss = 0.9 + trait(i + SALT, 1) * 0.5;

  return {
    x: Math.round(x + (trait(i + SALT, 2) - 0.5) * 16 + (trait(i + SALT, 3) - 0.6) * age),
    y: Math.round(top - age * toss + GRAVITY * age * age),
    slant: SLANTS[(i + Math.floor(age / 4)) % SLANTS.length],
  };
}

export function drawStrawToss(painter, { spot, ready, colors }) {
  for (let i = 0; i < STRAWS; i++) {
    const { x, y, slant } = strawAt(i, spot, ready);
    painter.use(colors.hat[i % 3 === 2 ? 1 : 0]);
    slant.forEach((lower, step) => painter.rect(x + step, y + lower, 1, 1));
  }
}
