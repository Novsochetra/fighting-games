import { describe, expect, it } from 'vitest';
import { stopsAlong } from '../../../../dev/scan/src/camera-stops.js';
import { waterData } from '../../../../dev/scan/src/data/water-data.js';
import { planShots, scanZones } from '../../../../dev/scan/src/plan-shots.js';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../../src/config.js';

const MISSION = {
  name: 'Test Road',
  zones: [
    { label: 'Field', left: 0, right: 900 },
    { label: 'Canal', left: 1000, right: 1900, exit: { ride: 60 } },
    { label: 'Cave', left: 2400, right: 3000 },
  ],
};

describe('where the camera stands for a scan', () => {
  it('covers the way from wall to wall, each picture lapping over the last', () => {
    const stops = stopsAlong({ from: 100, to: 1500, screen: VIEW_WIDTH });

    expect(stops[0]).toBe(100);
    expect(stops.at(-1)).toBe(1500 - VIEW_WIDTH);
    stops.slice(1).forEach((at, i) => expect(at - stops[i]).toBeLessThan(VIEW_WIDTH));
  });

  it('is one place for a zone no wider than the screen', () => {
    expect(stopsAlong({ from: 40, to: 200, screen: VIEW_WIDTH })).toEqual([40]);
  });
});

describe('the pictures of a mission', () => {
  it('leave out no road that is walked, but the way a ride carries the hero over', () => {
    const [field, canal, cave] = scanZones(MISSION);

    expect([field.left, field.right]).toEqual([0, 1000]);
    expect([canal.left, canal.right]).toEqual([1000, 1900]);
    expect(cave.left).toBe(2400);
  });

  it('are three of each place: all of it, no people or air, and the ground alone', () => {
    const { shots } = planShots(MISSION, { zone: '2' });
    const kinds = new Set(shots.map(({ kind }) => kind));

    expect([...kinds]).toEqual(['full', 'plain', 'ground']);
    expect(shots.every(({ zone }) => zone === '2')).toBe(true);
  });

  it('are refused for a zone the mission has not, with the ones it has', () => {
    expect(() => planShots(MISSION, { zone: '7' })).toThrow(/no zone 7 in Test Road.*0, 1, 2/);
  });
});

describe('the waters of a scan', () => {
  it('end with the road where a flood says no end', () => {
    const floods = [{ from: -Infinity, to: Infinity, level: 192.4 }];

    expect(waterData({ floods }, 3000)).toEqual([
      { x: 0, y: 192, width: 3000, height: VIEW_HEIGHT - 192 },
    ]);
  });

  it('are only those whose line shows', () => {
    const under = { from: 0, to: 50, level: VIEW_HEIGHT + 10 };
    const dry = { from: 0, to: 50, level: 150, dry: true };

    expect(waterData({ water: [under, dry] }, 3000)).toEqual([]);
  });
});
