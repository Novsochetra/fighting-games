// life on the open lake, all of it timed from the tick count so a replay draws the same frames: a
// flock of egrets crossing the sky now and then, and fish leaping by the convoy's ends
export const LAKE_LIFE = {
  flockEvery: 960,
  flockSize: 3,
  flockSpeed: 0.8,
  flockY: [62, 96],
  // how far each bird flies behind the one ahead, and how much higher
  flockStep: [18, 6],
  flapTicks: 7,
  leapEvery: 150,
  leapTicks: 6,
  leapSpots: 3,
};
