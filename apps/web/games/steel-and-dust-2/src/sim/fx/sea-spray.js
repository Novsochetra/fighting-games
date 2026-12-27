import { FX_COLORS } from '../../art/fx-colors.js';
import { WADE_COLORS } from '../../art/lake-colors.js';
import { randomBetween } from '../../lib/math.js';
import { floorBelow } from '../stage/terrain.js';

export function addSeaSpray(game, { x, y, count, direction = 0, style = 'sea' }) {
  const water = FX_COLORS[`${style}Spout`];
  for (let i = 0; i < count; i++) {
    game.particles.push({
      kind: 'drop',
      x: x + randomBetween(-6, 6),
      y: y - 2,
      vx: randomBetween(-1.2, 1.2) + direction * 0.6,
      vy: -randomBetween(1.6, 3.4),
      life: 30,
      maxLife: 30,
      color: i % 3 ? water[1] : water[0],
    });
  }
}

// what a foot treads up out of shallow water, gone again where it falls back into it (`level`)
export function addDrops(game, { x, level, count }) {
  for (let i = 0; i < count; i++) {
    game.particles.push({
      kind: 'drop',
      ...{ x: x + randomBetween(-5, 5), y: level - 1, level },
      vx: randomBetween(-0.7, 0.7),
      vy: -randomBetween(0.8, 1.9),
      life: 24,
      maxLife: 24,
      color: i % 2 ? WADE_COLORS.pale : WADE_COLORS.foam,
    });
  }
}

export function addSplinters(game, { x, y, count }) {
  for (let i = 0; i < count; i++) {
    game.particles.push({
      kind: 'splinter',
      x: x + randomBetween(-8, 8),
      y: y - 2,
      vx: randomBetween(-1.6, 1.6),
      vy: -randomBetween(1.4, 2.8),
      life: 40,
      maxLife: 40,
      color: FX_COLORS.deckSplinter[i % 2],
    });
  }
}

function drop(particle, terrain) {
  const lastY = particle.y;
  particle.vy = Math.min(4, particle.vy + 0.22);
  particle.x += particle.vx;
  particle.y += particle.vy;
  if (particle.y >= (particle.level ?? floorBelow(terrain, particle.x, lastY))) {
    particle.life = 0;
  }
}

function splinter(particle, terrain) {
  if (particle.resting) {
    return;
  }

  const lastY = particle.y;
  particle.vy = Math.min(4, particle.vy + 0.2);
  particle.x += particle.vx;
  particle.y += particle.vy;

  const floor = floorBelow(terrain, particle.x, lastY);
  if (particle.y >= floor) {
    const bounce = { vy: particle.vy * -0.35, vx: particle.vx * 0.5, bounced: true };
    Object.assign(particle, { y: floor - 1 }, particle.bounced ? { resting: true } : bounce);
  }
}

export const SEA_PARTICLE_MOVERS = { drop, splinter };
