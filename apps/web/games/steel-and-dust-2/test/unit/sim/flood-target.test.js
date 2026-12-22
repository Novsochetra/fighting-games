import { describe, expect, it } from 'vitest';
import { FLOOD } from '../../../src/data/flood.js';
import {
  easeLevel,
  floodTarget,
  wavesBefore,
  wavesDone,
} from '../../../src/sim/hazards/flood-target.js';

const row = (rise) => 184 - rise;

// two waves, on floors at 0 and 16, and a place at 900 that calls the water up
const FLOODED = {
  zone: 0,
  boss: false,
  levels: [-8, 6, 22].map(row),
  floors: [0, 16].map(row),
  limits: [row(FLOOD.ankle), row(16 + FLOOD.ankle), -Infinity],
  places: [110, 420],
  past: [{ at: 900, row: row(20) }],
  leave: 1152,
  turned: null,
};

const at = (progress) => {
  const still = { fighting: false, turned: false, x: 0, fought: 0 };

  return 184 - floodTarget(FLOODED, { ...still, ...progress });
};

describe('where the flood is going', () => {
  it('climbs with each wave behind, held to the ankles over the floors still ahead', () => {
    expect([0, 1, 2].map((done) => at({ done }))).toEqual([-8, 6, 22]);
    expect(at({ done: 2, x: 900 })).toBe(22);
    expect(at({ done: 1, x: 900 })).toBe(16 + FLOOD.ankle);
  });

  it('creeps to the lip of the floor being fought on, then over it to the ankles and no more', () => {
    const { patience } = FLOOD;
    expect(at({ done: 0, fighting: true, fought: patience - 1 })).toBeCloseTo(-2, 1);
    expect(at({ done: 0, fighting: true, fought: patience * 9 })).toBe(FLOOD.ankle);
  });

  it('creeps no higher than the end of the wave would bring it', () => {
    const low = { ...FLOODED, levels: [-8, -6, 22].map(row) };
    const long = { done: 0, fighting: true, fought: FLOOD.patience * 2, turned: false, x: 0 };
    expect(184 - floodTarget(low, long)).toBe(-6);
  });

  it('goes where a boss calls it', () => {
    const court = { ...FLOODED, boss: true, turned: row(4) };
    expect(floodTarget(court, { done: 0, turned: true, x: 0 })).toBe(row(4));
  });

  it('keeps one level all through a zone that names only one', () => {
    const canal = { ...FLOODED, levels: [row(-12)], limits: [-Infinity, -Infinity, -Infinity] };
    const progress = { fighting: true, fought: 900, turned: false, x: 0 };
    expect([0, 1].map((done) => floodTarget(canal, { ...progress, done }))).toEqual(
      Array(2).fill(row(-12)),
    );
  });
});

describe('the waves behind the heroes', () => {
  it('are counted by the stage', () => {
    const stage = { zoneIndex: 0, waveIndex: 1, inside: true, clear: false };
    expect(wavesDone(FLOODED, stage)).toBe(1);
    expect(wavesDone(FLOODED, { ...stage, clear: true })).toBe(2);
    expect(wavesDone(FLOODED, { ...stage, inside: false })).toBe(0);
    expect(wavesDone(FLOODED, { ...stage, zoneIndex: 1 })).toBe(2);
    expect(wavesDone({ ...FLOODED, zone: 1 }, stage)).toBe(0);
  });

  it('are counted by place for a hero set down there', () => {
    const before = (x, zoneIndex = 0) => wavesBefore(FLOODED, { zoneIndex, x });
    expect([50, 200, 500, 1200].map((x) => before(x))).toEqual([0, 0, 1, 2]);
    expect(before(0, 1)).toBe(2);
  });
});

describe('the pace of a rise', () => {
  it('eases to its target without passing it', () => {
    let level = 192;
    for (let i = 0; i < 500; i++) {
      const next = easeLevel(level, 178);
      expect(next).toBeLessThanOrEqual(level);
      expect(level - next).toBeLessThanOrEqual(FLOOD.fastest + 1e-9);
      level = next;
    }

    expect(level).toBe(178);
  });
});
