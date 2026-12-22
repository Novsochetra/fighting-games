import { describe, expect, it } from 'vitest';

import { DEADWOOD_CLOUDS, DEADWOOD_SPLINTERS } from '../../../../src/data/deadwood-fall.js';
import { burstDeadwood } from '../../../../src/sim/fx/deadwood-fx.js';
import { DEADWOOD_PARTICLE_DRAWS } from '../../../../src/render/fx/deadwood-particles.js';

const TREE = { x: 468, y: 152, length: 144, direction: 1 };

const landed = (topple = TREE) => {
  const game = {
    terrain: { ground: [{ x: 0, y: 200 }], platforms: [] },
    summons: [],
    particles: [],
    tick: 0,
  };
  burstDeadwood(game, topple);

  return game;
};

const spread = (values) => Math.max(...values) - Math.min(...values);
const distinct = (values) => new Set(values).size;

describe('the dead tree as it lands', () => {
  it('raises clouds of unlike kinds, heights and moments, never one even slab', () => {
    const { summons } = landed();

    expect(summons).toHaveLength(DEADWOOD_CLOUDS.length);
    expect(distinct(summons.map(({ sprite }) => sprite))).toBe(3);
    expect(spread(summons.map(({ y }) => y))).toBeGreaterThanOrEqual(32);
    expect(spread(summons.map(({ time }) => time))).toBeGreaterThanOrEqual(8);
  });

  it('leaves the lying trunk to be seen between the clouds on it', () => {
    const onTrunk = DEADWOOD_CLOUDS.filter(({ onFloor, up }) => !onFloor && Math.abs(up) < 16)
      .map(({ along }) => along * TREE.length)
      .sort((one, other) => one - other);
    const gaps = onTrunk.slice(1).map((at, i) => at - onTrunk[i]);

    expect(gaps.filter((gap) => gap >= 24).length).toBeGreaterThanOrEqual(2);
  });

  it('spreads its dust back from where the crown strikes', () => {
    const [plume, ...later] = DEADWOOD_CLOUDS;

    expect(plume).toMatchObject({ sprite: 'deadwoodPlume', delay: 0 });

    later.forEach(({ delay }) => expect(delay).toBeGreaterThan(0));
  });

  it('throws its splinters from scattered heights at scattered ticks, most off the crown', () => {
    const { particles } = landed();
    const byCrown = particles.filter(({ x }) => x > TREE.x + TREE.length / 2);

    expect(particles).toHaveLength(DEADWOOD_SPLINTERS.count);
    expect(distinct(particles.map(({ y }) => Math.round(y)))).toBeGreaterThan(12);
    expect(distinct(particles.map(({ wait }) => wait))).toBeGreaterThan(4);
    expect(byCrown.length).toBeGreaterThan(particles.length / 2);
    expect(particles.some(({ shape }) => shape === 'curl')).toBe(true);
  });

  it('draws no splinter before it breaks off', () => {
    const [splinter] = landed().particles;

    expect(() => DEADWOOD_PARTICLE_DRAWS.deadwood(null, { ...splinter, wait: 3 })).not.toThrow();
  });
});
