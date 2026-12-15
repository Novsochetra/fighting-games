// a back wall's ends broken off course by course (`broken`), not cut straight
export const BROKEN = { broken: true };

// a piece set into a wall has its foot `below` rows under the walk line, a negative raise
export const inWall = (name, places) => places.map(([offset, below]) => [offset, name, -below]);

// where a ride's painted shaft hands over to the zone's own wall, four courses under the walk line
// the ride lands on (`line`, a rise): the ride's cornice along it and roots hung under the cornice,
// each piece set by the rise of the ground over its spot (`places`: [offset, rise]); the roots
// take their three cuts in turn, so no fringe repeats along the joint
export const CORNICE_OVER_ROOTS = 18;
const ROOT_CUTS = ['ride-roots-a', 'ride-roots-b', 'ride-roots-c'];

export const rideJoint = (cornice, line, places) =>
  places.flatMap(([offset, rise], i) => [
    [offset, cornice, line + CORNICE_OVER_ROOTS - rise],
    [offset, ROOT_CUTS[i % ROOT_CUTS.length], line - rise],
  ]);
