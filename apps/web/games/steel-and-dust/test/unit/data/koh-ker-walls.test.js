import { describe, expect, it } from 'vitest';
import {
  CORNICE_OVER_ROOTS,
  inWall,
  rideJoint,
} from '../../../src/data/missions/specs/17-koh-ker-walls.js';

describe("what sits in Koh Ker's walls", () => {
  it('sets each piece at its offset, its foot that far below the walk line', () => {
    expect(
      inWall('top-niche', [
        [520, 40],
        [1010, 60],
      ]),
    ).toEqual([
      [520, 'top-niche', -40],
      [1010, 'top-niche', -60],
    ]);
  });
});

describe("where a ride's shaft hands over to a Koh Ker wall", () => {
  const places = [
    [128, 16],
    [192, 16],
    [256, 32],
    [512, 32],
  ];

  it('sets the cornice over the roots, both by the rise of the ground over each spot', () => {
    const joint = rideJoint('ride-cornice-top', -32, places);

    const cornices = joint.filter(([, name]) => name === 'ride-cornice-top');
    const roots = joint.filter(([, name]) => name.startsWith('ride-roots-'));

    expect(cornices.map(([, , raise]) => raise)).toEqual(
      places.map(([, rise]) => -32 + CORNICE_OVER_ROOTS - rise),
    );
    expect(roots.map(([, , raise]) => raise)).toEqual(places.map(([, rise]) => -32 - rise));
  });

  it('hangs its three root cuts in turn, so no fringe repeats along the joint', () => {
    const joint = rideJoint('ride-cornice-top', -32, places);

    const cuts = joint.filter(([, name]) => name.startsWith('ride-roots-')).map(([, name]) => name);

    expect(cuts).toEqual(['ride-roots-a', 'ride-roots-b', 'ride-roots-c', 'ride-roots-a']);
  });
});
