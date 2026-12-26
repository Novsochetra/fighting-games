import { describe, expect, it } from 'vitest';
import { PACK } from '../../src/sim/engine.js';
import { regions } from '../../src/sim/grid.js';
import { PG } from '../../src/sim/life.js';
import { Vector3 } from '../../src/vendor/three/three.module.min.js';
import { Flora } from '../../src/view/flora.js';

const RADIUS = 1600;
const REACH = 17;
const TREE = 7;
const GENES = 4;
const SHIP = new Vector3(0, 0, RADIUS + 2.7);

const planet = { i: 0, radius: RADIUS, g: 1, veg: new Float32Array(regions.n * 3) };
const view = {
  p: planet,
  seaR: 0,
  height: () => RADIUS,
  groundAt: () => ({ high: RADIUS, airy: 0, path: 9 }),
  isHole: () => false,
  isWay: () => false,
};

function forest() {
  const genes = Array.from({ length: PACK - GENES }, () => 0.5);
  genes[PG.habitat] = 1;
  const pack = Array.from({ length: regions.n }, (_, region) => [TREE, region, 0, 0.4, ...genes]);

  return { planet: planet.i, pack: pack.flat(), species: [{ id: TREE, last: genes }] };
}

function placesOf({ count, instanceMatrix }) {
  return Array.from({ length: count }, (_, i) =>
    new Vector3().fromArray(instanceMatrix.array, i * 16 + 12),
  );
}

function grownRound(clearing) {
  const flora = new Flora({});
  flora.hasGrass = false;
  flora.clearing = clearing;
  flora.request(view, forest(), new Vector3(0, 0, RADIUS));
  while (flora.job) {
    flora.work(50);
  }

  const trees = [...flora.kinds.values()].flatMap(({ mesh }) => placesOf(mesh));
  const inReach = (places) => places.filter((place) => place.distanceTo(SHIP) < REACH).length;

  return { trees, rocks: placesOf(flora.rocks), inReach };
}

describe('the plants round a ship that lands', () => {
  it('leave its place free of trees and rocks, and grow all round it', () => {
    const wild = grownRound(null);
    const { trees, rocks, inReach } = grownRound({ at: SHIP, reach: REACH });

    expect(wild.inReach([...wild.trees, ...wild.rocks])).toBeGreaterThan(0);
    expect(inReach([...trees, ...rocks])).toBe(0);
    expect(trees.length).toBeGreaterThan(100);
    expect(rocks.length).toBeGreaterThan(10);
  });
});
