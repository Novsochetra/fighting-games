import { describe, expect, it } from 'vitest';
import {
  SEA_PARTICLE_MOVERS,
  addSeaSpray,
  addSplinters,
} from '../../../../src/sim/fx/sea-spray.js';

const FLOOR = 180;
const terrain = { heights: new Int16Array(400).fill(FLOOR), platforms: [], water: [] };

function flown(particle, ticks) {
  for (let i = 0; i < ticks && particle.life > 0; i++) {
    particle.life--;
    SEA_PARTICLE_MOVERS[particle.kind](particle, terrain);
  }

  return particle;
}

describe("a sea boss's slam", () => {
  it('throws up drops of spray that are gone where they land on the deck', () => {
    const game = { particles: [] };

    addSeaSpray(game, { x: 200, y: FLOOR, count: 8 });

    expect(game.particles.map(({ kind }) => kind)).toEqual(Array(8).fill('drop'));
    expect(game.particles.every(({ vy }) => vy < 0)).toBe(true);
    expect(game.particles.map((drop) => flown(drop, 60).life)).toEqual(Array(8).fill(0));
  });

  it('kicks up splinters of the deck that tumble, bounce once and lie on it', () => {
    const game = { particles: [] };

    addSplinters(game, { x: 200, y: FLOOR, count: 4 });

    const flying = game.particles.map((splinter) => flown({ ...splinter, life: 200 }, 200));

    expect(flying.every(({ resting, y }) => resting && y === FLOOR - 1)).toBe(true);
  });
});
