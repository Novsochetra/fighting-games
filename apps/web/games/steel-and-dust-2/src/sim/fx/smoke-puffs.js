import { FX_COLORS } from '../../art/fx-colors.js';

const FAN_PUFFS = [
  { up: 18, vx: 3.2, size: 2 },
  { up: 12, vx: 2.6, size: 3 },
  { up: 6, vx: 2.1, size: 2 },
  { up: 15, vx: 1.6, size: 1 },
];

export function addSmokePuff(game, { x, y, vx = 0, vy = -0.1, size, life }) {
  game.particles.push({ kind: 'smokePuff', x, y, vx, vy, size, life, maxLife: life });
}

export function addFanPuffs(game, { x, y, facing }) {
  for (const { up, vx, size } of FAN_PUFFS) {
    addSmokePuff(game, { x, y: y - up, vx: vx * facing, size, life: 24 });
  }
}

export function addPotBreak(game, { x, y }) {
  game.particles.push({ kind: 'emberFlash', x, y: y - 4, vx: 0, vy: 0, life: 8, maxLife: 8 });

  for (let i = 0; i < 7; i++) {
    const side = i - 3;
    const color = i % 2 ? FX_COLORS.potClay : FX_COLORS.potDark;
    game.particles.push({
      kind: 'chunk',
      x,
      y: y - 4,
      vx: side * 0.55,
      vy: -3 + Math.abs(side) * 0.35,
      life: 30,
      color,
    });
  }

  for (const side of [-1, 0, 1]) {
    addSmokePuff(game, { x: x + side * 7, y: y - 5, vx: side * 1.1, vy: -0.4, size: 3, life: 26 });
  }
}

export const SMOKE_PARTICLE_MOVERS = {
  smokePuff(particle) {
    particle.x += particle.vx;
    particle.y += particle.vy;
    particle.vx *= 0.93;
  },

  emberFlash() {},
};
