import { describe, expect, it } from 'vitest';
import { flight, visit } from '../../../../src/render/scene/ambient/np-flights.js';

const LINE = [
  [400, 80],
  [200, 60],
  [-30, 70],
];
const bird = { line: LINE, ticks: 600, every: 900, late: 0, off: 0, bird: 0 };

const ticksOf = (count) => Array.from({ length: count }, (_, tick) => tick);

describe('a bird of a flock', () => {
  it('flies one long line from end to end, its bill the way it goes', () => {
    const [first, last] = [flight(bird, 0), flight(bird, 599)];

    expect(first.x).toBeGreaterThan(390);
    expect(last.x).toBeLessThan(-20);
    expect(first.direction).toBe(-1);
  });

  it('never jumps from one tick to the next', () => {
    const places = ticksOf(600).map((tick) => flight(bird, tick));
    const steps = places.slice(1).map((place, i) => Math.abs(place.x - places[i].x));

    expect(Math.max(...steps)).toBeLessThan(1.5);
  });

  it('beats its wings most of the way and holds them still now and then', () => {
    const poses = ticksOf(600).map((tick) => flight(bird, tick).pose);
    const gliding = poses.filter((pose) => pose === 'glide').length;

    expect(gliding).toBeGreaterThan(60);
    expect(gliding).toBeLessThan(300);
  });

  it('comes behind its leader, and is away between two crossings', () => {
    expect(flight({ ...bird, late: 40 }, 20)).toBeNull();
    expect(flight({ ...bird, late: 40 }, 45)).not.toBeNull();
    expect(flight(bird, 700)).toBeNull();
  });
});

const COME = 260;
const STAY = 500;
const GO = 240;
const landing = {
  from: [-200, 60],
  spot: [50, 140],
  to: [400, 50],
  come: COME,
  stay: STAY,
  go: GO,
  every: 1600,
};

describe('a bird that comes down', () => {
  it('glides in, banks, lands with its legs down and stands on its spot', () => {
    const poses = [...new Set(ticksOf(COME + 1).map((tick) => visit(landing, tick).pose))];

    expect(poses).toEqual(['beat', 'glide', 'bank', 'land-0', 'land-1', 'stand-0']);
    expect(visit(landing, COME)).toMatchObject({ x: 50, y: 140 });
  });

  it('looks round and fishes while it stands, and never slides', () => {
    const stood = ticksOf(STAY).map((tick) => visit(landing, COME + tick));

    expect(new Set(stood.map(({ x }) => x)).size).toBe(1);
    expect(new Set(stood.map(({ pose }) => pose))).toEqual(
      new Set(['stand-0', 'stand-1', 'stand-2']),
    );
  });

  it('crouches before it leaps, then is gone until its next turn', () => {
    expect(visit(landing, COME + STAY + 3).pose).toBe('stand-3');
    expect(visit(landing, COME + STAY + 100)).toMatchObject({ pose: 'beat', direction: 1 });
    expect(visit(landing, COME + STAY + GO + 5)).toBeNull();
  });
});
