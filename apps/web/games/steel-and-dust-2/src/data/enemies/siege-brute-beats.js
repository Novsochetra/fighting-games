// the beats of what the Siege Brute does, in ticks from the start of each act (sim/bosses/siege-brute/):
// the acts, the signs drawn before them and the lengths of his moves are all told by these
export const STAND = { over: 40 };
export const HAMMER = { up: 10, lock: 28, swings: 46, lands: 50, over: 92 };
export const GUN = { turns: 6, bursts: [46, 96], over: 148 };
export const LONG_GUN = { ...GUN, bursts: [46, 90, 134], over: 184 };
export const CHARGE = { smokes: 10, vents: 20, runs: 46, over: 122 };
export const BOMBS = { tips: 8, first: 16, between: 12, over: 128 };
export const CRUSH = { jumps: 20, gone: 34, lock: 58, falls: 76, lands: 84, over: 126 };
export const REST = { sinks: 8, wakes: 116, over: 138 };
// what he needs to get his breath back after a charge
export const SPENT = { sinks: 4, wakes: 78, over: 96 };
export const WRATH = { reels: 20, roar: 30, calm: 68, over: 84 };
export const RISE = {
  shakes: 12,
  falls: 58,
  lands: 68,
  stands: 100,
  named: 108,
  over: 164,
};
export const END = {
  struck: 30,
  kneels: 38,
  // his lamps go out from his back down
  dims: 62,
  dark: 120,
  falls: 132,
  told: 162,
  loot: 262,
  rest: 300,
};

// how far before him each blow lands, half of the floor it covers, and how high it reaches
export const HAMMER_AT = { ahead: 76, half: 24, tall: 74, lunges: 90 };
export const CRUSH_AT = { half: 30, tall: 54 };
// what of him strikes as he runs is low enough to be jumped
export const RUN_AT = { half: 30, tall: 26, speed: 4.6 };
// where his gun's mouth and his tank are, from his feet
export const MUZZLE = { ahead: 48, up: 54 };
export const TANK = { ahead: -34, up: 112 };
// and the ends of his stacks, which go up and down with him
export const STACKS = {
  idle: { ahead: -22, up: 106 },
  ram: { ahead: 4, up: 92 },
  tank: { ahead: -16, up: 124 },
  hot: { ahead: -14, up: 110 },
  ko: { ahead: -4, up: 100 },
};
// how high over the floor his bullets fly, how many make a burst, and how close they follow
export const BURST = { lane: 13, shots: 3, between: 5 };
// how far apart his bombs fall, half of what each burns, and how long its mark lies there first
export const BOMB_AT = { half: 17, tall: 46, apart: 62, warn: 50, burns: 14 };
