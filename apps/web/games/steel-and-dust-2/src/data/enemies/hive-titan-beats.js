// the beats of what the Hive Titan does, in ticks from the start of each act (sim/bosses/hive-titan/): the acts, the
// signs drawn before them and the lengths of his moves are all told by these
export const PALM = { lock: 46, fall: 56, land: 61, turn: 72, over: 86 };
export const SWEEP = { set: 24, rush: 62, crossing: 58, over: 122 };
export const CLAP = { set: 26, aim: 46, rush: 62, meet: 84, over: 100 };
export const BREATH = { low: 26, pull: 46, bite: 192, over: 214 };
export const STONES = { puff: 6, spit: 46, every: 15, after: 18 };
export const RINGS = {
  rise: 30,
  swallow: 64,
  first: 78,
  every: 96,
  wait: 36,
  closed: 132,
  after: 14,
};
export const RISE = {
  stir: 18,
  there: 104,
  // each claw starts to fall, how long it takes, and how long it stands in the floor
  claws: [62, 78],
  falls: 12,
  stands: 22,
  lights: 116,
  roar: 142,
  calm: 186,
  over: 204,
};
export const WRATH = { roar: 28, calm: 74, over: 92 };
export const STUN = { reel: 18, wake: 214, over: 226, takes: 0.15 };
// a hand that has struck lies open, cracked with light, and the light goes out a little before it lifts
// or, once it has taken this share of his strength, at once
export const LIE = { over: 108, dims: 98, takes: 0.07 };
export const TIRED = { over: 116, lifts: 106, takes: 0.085 };
export const DRIFT = { over: 40 };

export const stonesOver = (count) => STONES.spit + STONES.every * (count - 1) + STONES.after;
export const ringsOver = (count) =>
  RINGS.first + RINGS.every * (count - 1) + RINGS.closed + RINGS.after;
