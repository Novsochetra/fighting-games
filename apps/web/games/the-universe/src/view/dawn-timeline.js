import { clamp, lerp, smooth } from '../sim/core.js';

// How far the camera stands from the galaxy, in the units of the map of all galaxies, as the
// universe ages: far enough out to see it fill with galaxies, then down into one arm of one of them.
const APPROACH = [
  [300, 12],
  [500, 8],
  [600, 4.6],
  [690, 3.4],
  [795, 0.12],
];
const STARTS = 200;
const ENDS = 805;

export const isDawn = (time) => time > STARTS && time < ENDS;

export function distanceAt(time) {
  const next = APPROACH.findIndex(([at]) => at > time);
  if (next < 1) {
    return next === 0 ? APPROACH[0][1] : APPROACH[APPROACH.length - 1][1];
  }

  const [fromTime, from] = APPROACH[next - 1];
  const [toTime, to] = APPROACH[next];

  return from * (to / from) ** clamp((time - fromTime) / (toTime - fromTime));
}

export const allGalaxiesLight = (time) => smooth(290, 390, time) * smooth(740, 660, time);
export const ownGalaxyLight = (time) => smooth(560, 620, time) * smooth(ENDS, 750, time);

// The gas and first stars give way to the galaxies they gather into, and come back as the cloud
// the first star with planets is born from.
export const gasLeft = (time) => lerp(smooth(440, 320, time), 1, smooth(690, 790, time));
