const GRASS_SEEN = 120;

export const PLANT_BUDGET = 3;

// a new ring of plants takes about 50 ms to work out, and a jet pack crosses 14 m in a tenth of a
// second, so high up, where a tree is small, the ring is asked for less often
export function plantPace(high, dist) {
  return {
    apart: 14 + dist * 0.08 + Math.min(60, Math.max(0, high - 20) * 0.3),
    hasGrass: high < GRASS_SEEN,
  };
}
