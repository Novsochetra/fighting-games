import { describe, expect, it } from 'vitest';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { layoutPair } from '../../../src/data/missions/pair-layout.js';

describe('the ground of a boss of two bodies', () => {
  it('is laid from the left wall of its zone, its plinths and its perch', () => {
    const pair = { plinths: [40, 200], faces: [-1, 1], perch: { at: 120, up: 72 } };
    expect(layoutPair(pair, 1000)).toEqual({
      plinths: [1040, 1200],
      rise: 0,
      faces: [-1, 1],
      perch: { x: 1120, up: 72 },
    });
  });

  it('has them look at each other unless the zone says otherwise', () => {
    const { faces } = layoutPair({ plinths: [40, 200], perch: { at: 120, up: 72 } }, 0);
    expect(faces).toEqual([1, -1]);
  });

  it('is written for every road whose boss has a twin, the leader asleep on his own plinth', () => {
    const roads = MISSIONS.filter(({ boss }) => ENEMY_TYPES[boss].twin);
    expect(roads.map((mission) => mission.theme)).toEqual(['samborPreiKuk']);
    for (const { zones } of roads) {
      const { pair, waves, left, right } = zones.at(-1);
      expect(waves[0].waitsAt).toBe(pair.plinths[0]);
      expect(waves[0].wakes).toBeGreaterThan(0);
      for (const x of [...pair.plinths, pair.perch.x]) {
        expect(x).toBeGreaterThan(left + 30);
        expect(x).toBeLessThan(right - 30);
      }
    }
  });
});
