import { describe, expect, it } from 'vitest';
import { scatterDecor } from '../../../../src/land/cave/scatter.js';
import { apart, dot, unit } from '../../../../src/land/vectors.js';
import { Rng } from '../../../../src/sim/core.js';

const ROOMS = [
  { at: [0, 1000, 0], wide: 25 },
  { at: [80, 1000, 0], wide: 25 },
];
const POOL = { at: [0, 995, 0], wide: 9 };
const SURFACES = [
  { high: 995, out: [0, 1, 0] },
  { high: 1005, out: [0, -1, 0] },
  { high: 1000, out: [0, 0, 1] },
];

function skinOf(count) {
  const random = new Rng(3, 1);
  const points = Array.from({ length: count }, (_, i) => {
    const { high, out } = SURFACES[i % 3];
    const { at, wide } = ROOMS[i % 2];

    return { at: [at[0] + random.range(-wide, wide), high, random.range(-wide, wide)], out };
  });

  return {
    places: Float32Array.from(points.flatMap(({ at }) => at)),
    normals: Float32Array.from(points.flatMap(({ out }) => out)),
    depths: new Float32Array(count).fill(20),
  };
}

const decorOf = (kind) =>
  scatterDecor({ seed: 5, rooms: ROOMS, pool: POOL, theme: { kind } }, skinOf(6000));
const leanOf = ({ at, out }) => dot(out, unit(at));

describe('the things that grow in a cave', () => {
  const { spike, stump, mushroom, shelf } = decorOf('glow');

  it('each keep to their own surface', () => {
    [spike, stump, mushroom, shelf].forEach((spots) => expect(spots.length).toBeGreaterThan(5));
    expect(spike.every((spot) => leanOf(spot) < -0.5)).toBe(true);
    expect([...stump, ...mushroom].every((spot) => leanOf(spot) > 0.5)).toBe(true);
    expect(shelf.every((spot) => Math.abs(leanOf(spot)) < 0.5)).toBe(true);
  });

  it('stay out of the pool', () => {
    const onFloors = [...stump, ...mushroom, ...decorOf('crystal').crystal].filter(
      (spot) => leanOf(spot) > 0.5,
    );
    onFloors.forEach(({ at }) => expect(apart(at, POOL.at)).toBeGreaterThanOrEqual(POOL.wide));
  });

  it('leave a gap to the next of their kind', () => {
    mushroom.forEach(({ at }, i) =>
      mushroom.slice(i + 1).forEach((other) => expect(apart(at, other.at)).toBeGreaterThan(3)),
    );
  });

  it('light each room in its own color', () => {
    const lampsIn = (isHere) =>
      new Set(
        mushroom.filter(({ at, shade }) => shade < 0.8 && isHere(at)).map(({ lamp }) => lamp),
      );
    expect([...lampsIn(([x]) => x < 40)]).toEqual([0]);
    expect([...lampsIn(([x]) => x > 40)]).toEqual([1]);
  });
});
