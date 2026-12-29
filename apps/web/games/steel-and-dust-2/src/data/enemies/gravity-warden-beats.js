// the beats of what the Gravity Warden does, in ticks from the start of each act (sim/bosses/gravity-warden/):
// the acts, the signs drawn before them and the lengths of his moves are all told by these
export const HAMMER = { up: 6, lock: 33, falls: 46, lands: 50, over: 82, again: 56 };
export const TWIN = { up: 8, lock: 34, falls: 51, lands: 55, over: 92 };
export const SWEEP = { set: 8, lock: 44, goes: 52, ends: 74, over: 96 };
export const SUN = { up: 10, thrown: 54, flies: 96, over: 166 };
export const PULL = { opens: 14, draws: 24, blinks: [118, 131, 144], bursts: 160, over: 190 };
export const ZERO = {
  spins: 80,
  eases: 24,
  // the ticks weight comes back on, how long before each its columns are marked, and how long it stays
  falls: [178, 270, 362],
  warn: 66,
  heavy: 34,
  over: 404,
};
export const HOVER = { over: 34 };
export const REST = { sinks: 12, wakes: 96, over: 112 };
export const STRUCK = { reels: 18, wakes: 150, over: 168 };
export const WRATH = { roar: 26, calm: 60, over: 76 };
export const RISE = {
  rumbles: [0, 26, 52],
  // when each piece of his ring leaves the ground behind the wall, one after another
  rings: 10,
  between: 9,
  climbs: 46,
  comes: 92,
  there: 142,
  eyes: [152, 162, 172],
  wakes: 184,
  named: 192,
  over: 232,
};
export const END = {
  struck: 26,
  rings: 14,
  between: 10,
  drifts: 6,
  sinks: 44,
  dims: 78,
  dark: 134,
  falls: 142,
  rolls: 176,
  floats: 214,
  out: 290,
  told: 172,
  loot: 312,
  rest: 348,
};

// how far before him each blow lands, half of the floor it covers, and how high it reaches
export const HAMMER_AT = { ahead: 50, half: 18, tall: 96 };
export const TWIN_AT = { ahead: 40, half: 29, tall: 96 };
// the arm he sweeps with, held out at the height of a man's waist, and how far he slides with it
export const SWEEP_AT = { ahead: 50, half: 14, low: 18, high: 38, slides: 96 };
export const SUN_AT = { ahead: 4, up: 86, bursts: 38 };
export const RING_AT = { half: 58, tall: 92 };
