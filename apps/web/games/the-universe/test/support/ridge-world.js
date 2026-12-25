import { crustAt, heightAt, makeCrust } from '../../src/sim/terrain.js';
import { makeRidges, settleRidges } from '../../src/land/ridge/ridges.js';
import { unit } from '../../src/land/vectors.js';

const SHAPE = {
  drift: 1,
  uplift: 0.9,
  rough: 0.8,
  pits: 0,
  cones: 0,
  impacts: [],
  mesa: 0,
  spire: 0,
  dune: 0,
};

const PLANET = {
  radius: 1594,
  relief: 160,
  T: 288,
  grad: 40,
  lapse: 20,
  volc: 0.1,
  stage: 4,
  water: 1,
  sea: 0.1,
  magma: 0,
  shape: SHAPE,
};

export function ridgeWorld({ seed = 42, ...changes } = {}) {
  const planet = { ...PLANET, ...changes };
  const crust = crustAt(makeCrust(seed), planet.shape);
  const ground = (at) => heightAt(crust, at[0], at[1], at[2]);
  const ridges = makeRidges(crust.seed, planet.radius);
  settleRidges(ridges, planet, ground);

  return { planet, crust, ridges, ground };
}

export const aimsAround = (count) =>
  Array.from({ length: count }, (_, i) => {
    const y = 1 - (2 * (i + 0.5)) / count;
    const flat = Math.sqrt(1 - y * y);

    return unit([flat * Math.cos(i * 2.39996), y, flat * Math.sin(i * 2.39996)]);
  });
