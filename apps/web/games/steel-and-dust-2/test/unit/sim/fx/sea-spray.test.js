import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { POOL_LEVEL } from '../../../../src/data/missions/moats.js';
import { addDust } from '../../../../src/sim/fx/particles.js';
import {
  SEA_PARTICLE_MOVERS,
  addDrops,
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

describe('a foot that comes down in shallow water', () => {
  const level = FLOOR - 4;

  it('throws up drops that are gone where they fall back into it', () => {
    const game = { particles: [] };

    addDrops(game, { x: 200, level, count: 5 });
    const fallen = game.particles.map((drop) => flown({ ...drop, life: 200 }, 200));

    expect(fallen).toHaveLength(5);
    expect(fallen.every(({ life, y }) => life === 0 && y >= level && y < FLOOR)).toBe(true);
  });

  it('kicks up drops where a dry one kicks up dust', () => {
    const missionIndex = MISSIONS.findIndex(({ wades }) => wades);
    const { from } = MISSIONS[missionIndex].shallows[0];
    const kindsAt = (y) => {
      const game = { missionIndex, stage: { zoneIndex: 0 }, particles: [] };
      addDust(game, { x: from + 40, y, count: 2 });

      return new Set(game.particles.map(({ kind }) => kind));
    };

    expect(kindsAt(POOL_LEVEL + 4)).toEqual(new Set(['drop']));
    expect(kindsAt(POOL_LEVEL - 4)).toEqual(new Set(['dust']));
  });
});
