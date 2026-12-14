import { describe, expect, it } from 'vitest';

import {
  reachableX,
  rideStretches,
  roadStartAt,
  zoneIndexAt,
  zoneStartX,
} from '../../../../../dev/tour/src/timeline/road.js';

// two zones joined by a lift that carries the heroes from x 1000 to x 1400, then a boss
const MISSION = {
  length: 2400,
  zones: [
    { left: 300, right: 1000, exit: { kind: 'lift' } },
    { left: 1400, right: 2000 },
    { left: 2016, right: 2400, boss: true },
  ],
};

describe('the tour timeline road', () => {
  it('knows the stretch a ride carries the heroes over', () => {
    expect(rideStretches(MISSION)).toEqual([{ from: 1000, to: 1400, zone: 0 }]);
  });

  it('lands a seek on a ride stretch where the ride sets the heroes down', () => {
    expect(reachableX(MISSION, 1200)).toBe(1440);
    expect(reachableX(MISSION, 700)).toBe(700);
  });

  it('keeps a seek off the road ends', () => {
    expect(reachableX(MISSION, -50)).toBe(40);
    expect(reachableX(MISSION, 9999)).toBe(2360);
  });

  it('puts x in the zone ahead until its right edge is passed', () => {
    expect(zoneIndexAt(MISSION, 100)).toBe(0);
    expect(zoneIndexAt(MISSION, 1500)).toBe(1);
    expect(zoneIndexAt(MISSION, 2005)).toBe(2);
    expect(zoneIndexAt(MISSION, 2399)).toBe(2);
  });

  it('starts the road past a ride where the ride lands', () => {
    expect(roadStartAt(MISSION, 700)).toBe(0);
    expect(roadStartAt(MISSION, 1500)).toBe(1400);
  });

  it('starts a zone a step inside its left edge, and the first at the road', () => {
    expect(zoneStartX(MISSION, 0)).toBe(40);
    expect(zoneStartX(MISSION, 1)).toBe(1440);
  });
});
