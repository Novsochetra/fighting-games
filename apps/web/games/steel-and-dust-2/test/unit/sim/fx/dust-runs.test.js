import { describe, expect, it } from 'vitest';
import { dustEdges, dustRuns } from '../../../../src/sim/fx/dust-runs.js';

const SPOT = { x: 100, y: 184, reach: 40 };
const spread = (floorAt, rest) => dustRuns(floorAt, { ...SPOT, ...rest });
const at = (runs, column) => runs.filter(({ from, to }) => column >= from && column < to);

// Bug: the ring of Krut's landing was painted on the face of the court's step, and the puff of a leap hung half
// over the edge of its ledge as a slanted plank.
describe('low dust that rolls out over a floor', () => {
  it('lies level on a level one, in two pieces that meet at its middle', () => {
    expect(spread(() => 184)).toEqual([{ from: -39, to: 40, shift: 0, floor: 0 }]);
  });

  it('climbs a low step at once, so nothing of it is seen on the face', () => {
    const runs = spread((x) => (x < 80 ? 172 : 184));

    expect(at(runs, -21)).toEqual([{ from: -39, to: -20, shift: -12, floor: -12 }]);
    expect(at(runs, -20)[0]).toMatchObject({ shift: 0, floor: 0 });
  });

  it('ends at a wall', () => {
    expect(Math.min(...spread((x) => (x < 80 ? 100 : 184)).map(({ from }) => from))).toBe(-20);
  });

  it('ends round at an edge: lower and lower over a few px, and hanging a little', () => {
    const runs = spread((x) => (x > 110 ? 400 : 184));
    const nose = runs.filter(({ from }) => from > 10);

    expect(Math.max(...runs.map(({ to }) => to))).toBe(17);
    nose.reduce((before, { tall, shift }) => {
      expect(tall).toBeLessThan(before.tall);
      expect(shift).toBeGreaterThanOrEqual(before.shift);

      return { tall, shift };
    });
    expect(nose.at(-1)).toMatchObject({ tall: 2, shift: 3 });
  });

  it('begins again on a floor a little lower, out of nothing at the foot of the face', () => {
    const runs = spread((x) => (x > 110 ? 200 : 184));

    expect(at(runs, 11)).toContainEqual({ from: 11, to: 13, shift: 16, floor: 16, tall: 1 });
    expect(at(runs, 36)).toEqual([{ from: 26, to: 40, shift: 16, floor: 16 }]);
  });
});

describe('a cloud too high to end at a step', () => {
  it('is one body that leans over it', () => {
    const runs = spread((x) => (x > 110 ? 196 : 184), { high: 58 });

    expect(at(runs, 14)[0]).toMatchObject({ floor: 12 });
    expect(at(runs, 14)[0].shift).toBeLessThan(6);
    expect(at(runs, 39)).toEqual([expect.objectContaining({ shift: 12, floor: 12 })]);
  });

  it('is soon gone where there is nothing under it', () => {
    const runs = spread((x) => (x > 110 ? 400 : 184), { high: 58 });

    expect(Math.max(...runs.map(({ to }) => to))).toBeLessThan(28);
  });
});

describe('the edges dust runs out over', () => {
  it('are told with the way it goes and the depth under them', () => {
    const lowered = (x) => (x > 110 ? 200 : 184);
    const steps = (x) => (x < 90 ? 400 : lowered(x));

    expect(dustEdges(steps, SPOT)).toEqual([
      { at: -11, way: -1, y: 184, drop: 216 },
      { at: 11, way: 1, y: 184, drop: 16 },
    ]);
  });
});
