import { describe, expect, it } from 'vitest';
import { PACK } from '../../../../src/sim/engine.js';
import { nearest, regions } from '../../../../src/sim/grid.js';
import { AG } from '../../../../src/sim/life.js';
import { Vector3 } from '../../../../src/vendor/three/three.module.min.js';
import { siteWorth } from '../../../../src/motion/landing/site-worth.js';

const UP = new Vector3(0, 1, 0);
const AIM = new Vector3(0.1, 1, 0).normalize();
const LAND = 1600;
const GENES = 4;

const planet = { i: 2, T: 290, grad: 0 };
const view = { seaR: 0, height: () => LAND };

const worth = ({ sun = UP, ...world } = {}) =>
  siteWorth({ view, planet, life: null, ...world }, { up: UP, sun })(AIM);

function herdAt(aim, planetId) {
  const pack = new Float32Array(PACK);
  pack[1] = nearest(regions, aim.toArray());
  pack[2] = 1;
  pack[GENES + AG.habitat] = 1;

  return { planet: planetId, pack };
}

describe('the worth of a landing site', () => {
  it('falls far for a site in the water or at its edge', () => {
    expect(worth() - worth({ view: { ...view, seaR: LAND - 1 } })).toBeCloseTo(3);
    expect(worth({ view: { ...view, seaR: LAND - 9 } })).toBeCloseTo(worth());
  });

  it('falls for a slope, for the night and for the cold', () => {
    const slope = { ...view, height: (x) => LAND + x * 1500 };

    expect(worth({ view: slope })).toBeLessThan(worth() - 1);
    expect(worth({ sun: UP.clone().negate() })).toBeLessThan(worth() - 1);
    expect(worth({ planet: { ...planet, T: 200 } })).toBeLessThan(worth());
  });

  it('grows with the animals that live there, on this planet only', () => {
    expect(worth({ life: herdAt(AIM, planet.i) })).toBeGreaterThan(worth());
    expect(worth({ life: herdAt(AIM, planet.i + 1) })).toBeCloseTo(worth());
  });
});
