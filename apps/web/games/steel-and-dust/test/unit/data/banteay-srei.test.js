import { describe, expect, it } from 'vitest';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { COVERS, DUST_TELL } from '../../../src/data/missions/specs/20-banteay-srei-tells.js';
import { BANTEAY_SREI } from '../../../src/data/missions/specs/20-banteay-srei.js';

const mission = MISSIONS.find((one) => one.theme === 'banteaySrei');
const specs = BANTEAY_SREI.zones;

describe("Banteay Srei's covers and ambushes", () => {
  it('are each big enough for a raider to crouch behind', () => {
    for (const [piece, { width, height }] of Object.values(COVERS)) {
      expect(width, piece).toBeGreaterThanOrEqual(30);
      expect(height, piece).toBeGreaterThanOrEqual(36);
    }
  });

  it('hide every ambush behind a cover of its own zone, giving itself away with the dust', () => {
    specs.forEach((spec) => {
      const covers = (spec.covers ?? []).map(([at]) => at);
      for (const wave of (spec.waves ?? []).filter((one) => one.ambush === 'hide')) {
        expect(covers, spec.label).toContain(wave.cover);
        expect(wave.tell).toBe(DUST_TELL);
      }
    });
  });

  it('leave some covers empty, so the player never knows which one hides a raider', () => {
    const hiding = specs.flatMap((spec) =>
      (spec.waves ?? []).filter((wave) => wave.ambush === 'hide').map((wave) => wave.cover),
    );
    const empty = specs.flatMap((spec) =>
      (spec.covers ?? []).filter(([at]) => !hiding.includes(at)),
    );

    expect(empty.length).toBeGreaterThanOrEqual(3);
  });
});

describe('the Ash King', () => {
  it("waits in the court as the last boss, in Gravel Khan's body until his own is drawn", () => {
    const king = ENEMY_TYPES.pheh;

    expect(mission.zones.at(-1).boss).toBe('pheh');
    expect(king.boss).toBe(true);
    expect(king.sprite).toBe('khanAsh');
    expect(king.hp).toBeGreaterThan(ENEMY_TYPES.khan.hp);
  });
});
