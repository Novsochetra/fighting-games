// the beats of what the Signal Tyrant does, in ticks from the start of each act (sim/bosses/signal-tyrant/):
// the acts, the signs drawn before them and the lengths of his moves are all told by these
export const COIL = { plants: 8, coils: [10, 20, 30], fires: 46, over: 80 };
// his second shot, over the head of one who stands, once he is roused
export const HIGH_COIL = { at: 58, coils: [8, 15, 22], fires: 36, over: 68 };
export const RAKE = { up: 12, lock: 25, strides: 36, lands: 46, over: 86 };
export const LEAP = { jumps: 18, gone: 32, lock: 56, falls: 74, lands: 82, over: 122 };
export const SKY = { fan: 12, first: 16, between: 18, warn: 46, burns: 12, over: 154 };
export const THREAD = {
  flies: 36,
  joins: 54,
  eyes: 62,
  rings: [98, 132, 166],
  lets: 178,
  over: 204,
};
export const FULL = {
  drives: 20,
  // the ticks each row of columns comes down on, and how long before it its marks are on the floor
  volleys: [104, 178, 252],
  warn: 56,
  burns: 14,
  eases: 24,
  over: 306,
};
export const CROWN = { hums: 210, climbs: 250, floods: 300, burns: 16 };
export const STAND = { over: 38 };
export const REST = { sinks: 8, wakes: 104, over: 126 };
export const STRUCK = { wakes: 106, over: 126 };
export const SLIP = { slides: 10, wakes: 116, over: 138 };
export const WRATH = { roar: 24, calm: 60, over: 76 };
export const RISE = {
  crown: 14,
  masts: [42, 58],
  column: 82,
  falls: 106,
  lands: 116,
  // the line in his helmet lights from its foot to its top
  line: [138, 176],
  stands: 184,
  named: 192,
  over: 242,
};
export const END = {
  struck: 26,
  kneels: 34,
  // his lamps go out from his blades down
  dims: 58,
  dark: 132,
  falls: 146,
  // the crown and the masts, for good, and then the keeper's eyes
  out: 196,
  freed: 222,
  told: 176,
  loot: 300,
  rest: 336,
};

// how far before him each blow lands, half of the floor it covers, and how high it reaches
export const RAKE_AT = { ahead: 52, half: 22, tall: 78, lunges: 104 };
export const LEAP_AT = { half: 28, tall: 54 };
// where his cannon's mouth is, from his feet, and how high over the floor his two shots fly
export const MUZZLE = { ahead: 82, up: 45 };
export const LANES = { low: 15, high: 47 };
export const COLUMN_AT = { half: 13, apart: 66, count: 4 };
export const VOLLEY_AT = { half: 18, apart: 44 };
export const FLOOD_TALL = 26;
