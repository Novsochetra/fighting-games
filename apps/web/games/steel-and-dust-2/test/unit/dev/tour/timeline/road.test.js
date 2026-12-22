import { describe, expect, it } from 'vitest';

import {
  nameAt,
  reachableX,
  rideLabel,
  rideName,
  rideSpotAt,
  rideStretches,
  roadStartAt,
  zoneIndexAt,
  zoneStartX,
} from '../../../../../dev/tour/src/timeline/road.js';

const LIFT = { kind: 'lift', x: 900, width: 80, shift: 620 };

// two zones joined by a lift, the road between them (x 1000 to 1400) walked by nobody, then a boss
const MISSION = {
  length: 2400,
  zones: [
    { label: 'Yard', left: 300, right: 1000, exit: LIFT },
    { label: 'Roof', left: 1400, right: 2000 },
    { left: 2016, right: 2400, boss: true },
  ],
};

describe('the tour timeline road', () => {
  it('knows the stretch a ride carries the heroes over', () => {
    expect(rideStretches(MISSION)).toEqual([{ from: 1000, to: 1400, zone: 0 }]);
  });

  it('finds how far along a ride a spot on its stretch is', () => {
    expect(rideSpotAt(MISSION, 1100)).toEqual({ zone: 0, share: 0.25 });
    expect(rideSpotAt(MISSION, 1000)).toBeNull();
    expect(rideSpotAt(MISSION, 1440)).toBeNull();
  });

  it('names a ride by the way it goes and the zone it reaches', () => {
    expect(rideName({ kind: 'fall' })).toBe('Fall');
    expect(rideName({ kind: 'lift', down: true })).toBe('Lift down');
    expect(rideLabel(MISSION, { zone: 0, share: 0.25 })).toBe('Lift up to Roof · 25%');
  });

  it('names a spot by its ride, or by its zone and place on the road', () => {
    expect(nameAt(MISSION, 1100)).toBe('Lift up to Roof · 25%');
    expect(nameAt(MISSION, 700)).toBe('Yard · x 700');
    expect(nameAt(MISSION, 1500)).toBe('Roof · x 1500');
  });

  it('sets the hero down on a ride stretch where the ride sets the heroes down', () => {
    expect(reachableX(MISSION, 1200)).toBe(1560);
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
    expect(zoneStartX(MISSION, 2)).toBe(2056);
  });

  it('starts a zone a lift reaches on the lift, where the game sets the heroes down', () => {
    expect(zoneStartX(MISSION, 1)).toBe(1560);
  });
});
