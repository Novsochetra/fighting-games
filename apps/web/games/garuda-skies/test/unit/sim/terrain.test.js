import { describe, expect, it } from 'vitest';
import { CELL, TILE } from '../../../src/config.js';
import { createJet } from '../../../src/sim/jet.js';
import { fly } from '../../../src/sim/fly.js';
import { startPlaces, returnPlace } from '../../../src/sim/places.js';
import { createTerrain } from '../../../src/sim/terrain.js';
import { AIRCRAFT } from '../../../src/data/aircraft.js';
import { WORLDS } from '../../../src/data/worlds.js';
import { seededRandom } from '../../../src/lib/random.js';
import { flatLand, landArrays, ridgeLand } from '../../support/land.js';
import { STEP, seatAt } from '../../support/pilots.js';

function closestPass({ flight }, { pitch, height, tall }) {
  const terrain = ridgeLand({ from: 2500, upto: 2900, tall });
  const jet = createJet({ x: 100, y: height, z: 400, heading: 0 }, flight);
  let closest = Infinity;
  let warned = false;

  while (jet.z < 3400) {
    fly(jet, { turn: 0, pitch, burner: false }, terrain, STEP);
    warned ||= jet.pullingUp;
    closest = Math.min(closest, jet.y - terrain.height(jet.x, jet.z));
  }

  return { closest, warned };
}

describe('the pull-up', () => {
  it.each(AIRCRAFT)('lifts $name over a 500 m wall, stick at rest', (aircraft) => {
    const { closest, warned } = closestPass(aircraft, { pitch: 0, height: 250, tall: 500 });

    expect(warned).toBe(true);
    expect(closest).toBeGreaterThan(12);
  });

  it.each(AIRCRAFT)('flares $name out of a full dive at flat ground', (aircraft) => {
    const jet = createJet({ x: 0, y: 600, z: 0, heading: 0 }, aircraft.flight);
    const terrain = ridgeLand({ from: -2, upto: -1, tall: 0 });
    let lowest = jet.y;
    for (let i = 0; i < 300; i++) {
      fly(jet, { turn: 0, pitch: -1, burner: true }, terrain, STEP);
      lowest = Math.min(lowest, jet.y);
    }

    expect(lowest).toBeGreaterThan(12);
    expect(lowest).toBeLessThan(150);
  });
});

describe('asking the land how high it is', () => {
  const terrain = createTerrain(landArrays((x, deep) => (x < 600 && deep < 600 ? 100 : 0)));

  it('blends between cells, and repeats every tile both ways', () => {
    expect(terrain.height(300, 300)).toBe(100);
    expect(terrain.height(600 - CELL / 2, 300)).toBeCloseTo(50);
    expect(terrain.height(300 - TILE, 300 + TILE * 2)).toBe(100);
  });

  it('knows land from water', () => {
    expect([terrain.isWater(300, 300), terrain.isWater(3000, 300)]).toEqual([false, true]);
    expect(terrain.isWater(-9000, -9000)).toBe(true);
  });
});

describe('where jets are put', () => {
  it.each(WORLDS)('starts eight apart and clear of high ground over $name', ({ id }) => {
    const places = startPlaces({ world: id, count: 8, terrain: flatLand(900) });

    expect(new Set(places.map(({ x, z }) => `${Math.round(x)} ${Math.round(z)}`)).size).toBe(8);
    expect(Math.min(...places.map(({ y }) => y))).toBeGreaterThanOrEqual(900 + 260);
  });

  it('brings a fallen jet back well away from whoever it is put near', () => {
    const [away, other] = [seatAt(1), seatAt(11, { x: 5000 })];
    away.alive = false;
    const random = seededRandom(3);

    for (let i = 0; i < 50; i++) {
      const spot = returnPlace({ seats: [away, other], away, terrain: flatLand(), random });
      const gap = Math.hypot(spot.x - other.jet.x, spot.z - other.jet.z);
      expect(gap).toBeGreaterThanOrEqual(1500);
      expect(gap).toBeLessThanOrEqual(2200);
      expect(spot.y).toBeGreaterThanOrEqual(260);
    }
  });
});
