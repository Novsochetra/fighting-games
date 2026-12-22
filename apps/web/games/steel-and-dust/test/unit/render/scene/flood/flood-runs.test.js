import { describe, expect, it } from 'vitest';
import { floodRuns } from '../../../../../src/render/scene/flood/flood-runs.js';
import { rowAt, standingFlood } from '../../../../support/flood-game.js';

const CAMERA = 1000;
const EDGE = 1200;

const meeting = (first, second, more = {}) => ({
  floods: [
    standingFlood(first, { to: EDGE, joined: { before: false, after: true } }),
    standingFlood(second, {
      zone: 1,
      from: EDGE,
      joined: { before: true, after: false },
      ...more,
    }),
  ],
});

describe('the water in view', () => {
  it('is one level run over the whole screen and the shake past its edges', () => {
    const flood = standingFlood(8);
    expect(floodRuns({ floods: [flood] }, CAMERA)).toEqual([
      { flood, from: 992, to: 1392, row: rowAt(8), lift: 3, fall: 0 },
    ]);
  });

  it('is nothing on a road without a flood, nor where one has ended', () => {
    expect(floodRuns({}, CAMERA)).toEqual([]);
    expect(floodRuns({ floods: [standingFlood(8, { to: 900 })] }, CAMERA)).toEqual([]);
  });

  it('follows its level only pixel by pixel, and as soon as it moves', () => {
    const flood = standingFlood(8, { level: 176.4 });
    const terrain = { floods: [flood] };
    expect(floodRuns(terrain, CAMERA)[0].row).toBe(176);
    expect(floodRuns(terrain, CAMERA)).toBe(floodRuns(terrain, CAMERA));

    flood.level = 175.4;
    expect(floodRuns(terrain, CAMERA)[0].row).toBe(175);
    expect(floodRuns(terrain, CAMERA + 40)[0].from).toBe(1032);
  });
});

describe('where two waters meet', () => {
  const runs = floodRuns(meeting(20, -12), CAMERA);

  it('steps down from one to the other without a gap or an upright edge', () => {
    expect(runs[0].from).toBe(992);
    expect(runs[runs.length - 1].to).toBe(1392);
    for (let i = 1; i < runs.length; i++) {
      expect(runs[i].from).toBe(runs[i - 1].to);
      expect(Math.abs(runs[i].row - runs[i - 1].row)).toBeLessThanOrEqual(1);
    }

    expect([runs[0].row, runs[runs.length - 1].row]).toEqual([rowAt(20), rowAt(-12)]);
  });

  it('runs down the way the ground does, most of all half way', () => {
    const falls = runs.map(({ fall }) => fall);
    expect(falls.every((fall) => fall >= 0)).toBe(true);
    expect(Math.max(...falls)).toBeGreaterThan(25);

    const other = floodRuns(meeting(-12, 20), CAMERA).map(({ fall }) => fall);
    expect(other.every((fall) => fall <= 0)).toBe(true);
  });

  it('goes down a long way in falls whose waves stand, and a short one in waves that run', () => {
    const standing = (first, second) =>
      floodRuns(meeting(first, second), CAMERA).some(({ stands }) => stands);
    expect([standing(20, -12), standing(-12, 20), standing(8, 2)]).toEqual([true, true, false]);
  });

  it('widens to the band a boat lies in on a lake', () => {
    const toLake = floodRuns(meeting(20, -12, { lake: true }), CAMERA);
    expect([toLake[0].lift, toLake[toLake.length - 1].lift]).toEqual([3, 10]);
  });
});
