// the beats of what the Prism Hunter does, in ticks from the start of each act (sim/bosses/prism-hunter/): the acts,
// the signs drawn before them and the lengths of his moves are all told by these
export const HOP = { leaves: 8, lands: 30, over: 36 };
export const THRUST = { lock: 24, lunges: 32, lands: 38, lifts: 54, over: 84 };
// his mirrors are in place once they have flown, and from then on the thin line shows where the light will run
export const LOW_BEAM = { opens: 14, flies: 12, fires: 54, burns: 12, over: 94 };
// his second beam, over the head of one who stands, once he is roused
export const HIGH_BEAM = { at: 74, opens: 0, flies: 4, fires: 42, burns: 12, over: 78 };
export const SHOT = { opens: 20, flies: 16, fires: 74, burns: 14, over: 114 };
export const LEAP = { jumps: 18, gone: 34, lock: 46, falls: 64, lands: 72, rises: 90, over: 116 };
export const DARTS = { hangs: 18, sweeps: 48, first: 64, between: 14, falls: 12, over: 176 };
export const CAGE = {
  calls: 16,
  // the ticks each row of crystals begins to break out on, and how long before it the floor cracks
  rows: [98, 194, 290],
  warn: 62,
  // they come one after the other, outward from him; each stands for so long, and then it breaks
  apart: 1.5,
  stands: 18,
  breaks: 20,
  eases: 26,
  over: 356,
};
export const STAND = { over: 36 };
export const KNEEL = { sinks: 8, wakes: 104, over: 124 };
export const LONG_KNEEL = { sinks: 8, wakes: 164, over: 184 };
export const STRUCK = { sinks: 12, wakes: 112, over: 132 };
export const WRATH = { shakes: 8, cracks: 38, calm: 60, over: 74 };
export const SLEEP = { over: 30 };
export const RISE = {
  lamps: [16, 32, 48, 64],
  lines: [72, 104],
  // he lifts his head, and his eyes are lit
  wakes: 108,
  stands: 142,
  mirrors: [152, 166, 180],
  mirrorComes: 26,
  named: 212,
  over: 258,
};
export const END = {
  struck: 8,
  mirrors: [30, 52, 74],
  falls: 104,
  plates: [106, 118, 132],
  // the lights of his ship go out for good, and the first stars come out
  dark: [150, 196],
  stars: [186, 270],
  told: 200,
  loot: 284,
  rest: 320,
};
