import { showing } from './false-naga-shows.js';

// a leap: its head goes straight up out of one pool, round in a high bow and straight down into the other,
// and all of its length after it. `leg` is how high its way is upright at either end, `pace` how far its head
// goes in a tick; from `ends` on it is through, its blades last
export const LEAP = { leg: 35, pace: 8.5, ends: 61 };

// the ten drawings of `leap`, one after another: from which tick, and how high over the water the drawing's
// own row is, from its first tick to its last. The bow stands still over both pools and the body runs
// through it: only what stands as a post in one pool goes up or down through its water. Its blades go in
// last (`pool`), on the far pool's own waterline
const STILL = [0, 0];
export const LEAP_DRAWN = [
  { at: 0, high: [-62, 6] },
  { at: 8, high: [-4, 4] },
  { at: 14, high: STILL },
  { at: 21, high: STILL },
  { at: 28, high: STILL },
  { at: 34, high: STILL },
  { at: 39, high: STILL },
  { at: 44, high: STILL },
  { at: 49, high: [2, -12] },
  { at: 54, high: [3, -60], pool: 'to' },
];

export const leaping = () =>
  showing(
    'leap',
    LEAP_DRAWN.map(({ at }, frame) => [at, frame]),
  );
