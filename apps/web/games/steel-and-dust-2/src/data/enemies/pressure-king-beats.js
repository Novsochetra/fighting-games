// the beats of what the Pressure King does, in ticks from the start of each act (sim/bosses/pressure-king/): the acts,
// the signs before them and the lengths of his moves are all told by these
export const WAIT = { turns: 5, stands: 11, over: 42 };
// one pace, both feet once: the ticks his weight goes over on, and how far on he stands then. Every foot that is down
// stays where it is, so the numbers are his pictures' own
export const WALK = { swaps: [12, 28, 40], at: [0, 52, 87, 100], over: 52 };
export const TURN = { turns: 6, over: 13 };
export const HARPOON = { line: 4, fires: 42, holds: 14, over: 124 };
export const CRUSHER = { up: 7, falls: 48, lands: 51, lifts: 76, over: 96 };
export const DRILL = { crouches: 6, goes: 56, bound: 12, bounds: 4, lands: 3, over: 105 };
export const OPEN = { opens: 4, shuts: 96, over: 104 };
export const SPENT = { opens: 4, shuts: 126, over: 134 };
export const STRUCK = { over: 20 };
export const BOMBS = {
  opens: 5,
  throws: 44,
  between: 9,
  flies: 58,
  fuse: 30,
  shuts: 84,
  over: 156,
};
export const PRESSURE = {
  swells: 8,
  first: 52,
  every: 32,
  soon: 28,
  blows: 10,
  fades: 14,
  over: 240,
};
export const FLOOD = {
  whitens: 6,
  rises: 34,
  stands: 90,
  strikes: [176, 296, 416],
  // how long before each he raises his claw to the sky
  warn: 62,
  shocks: 12,
  drains: 440,
  over: 482,
};
export const VENT = { swells: 6, vents: 24, shuts: 62, over: 78 };
export const WAKE = {
  bolts: [10, 62],
  belly: 76,
  eyes: [98, 112],
  clamps: [128, 140],
  crouches: 150,
  stands: 166,
  named: 184,
  calms: 222,
  over: 238,
};
export const END = {
  sits: 30,
  peeks: 84,
  looks: [112, 128],
  hops: 144,
  runs: 164,
  stops: 196,
  fist: 204,
  bubble: 246,
  flies: 264,
  away: 344,
  breaks: 250,
  told: 200,
  loot: 300,
  rest: 352,
};

// where he stands: in the middle, or one pace to a side of it, so a pace always brings him to the next
export const STANDS_APART = WALK.at[WALK.at.length - 1];
// half of the floor the claw covers, and how high over it: it lands under a ledge, so who stands on one is out of its way
export const CLAW_AT = { half: 22, tall: 46 };
// what of him strikes as he runs: from the tip of his drill back to his front foot, and how high
export const DRILL_AT = { back: 18, tall: 42 };
// how high over its floor the harpoon flies, low for one who stands on the dock and high for one on a ledge, and how
// far from the muzzle it has come down to there
export const HARPOON_AT = { low: 18, high: 68, drops: 66 };
export const BOMBS_AT = { apart: 84, half: 24, tall: 36 };
export const STEAM_AT = { joints: 6, half: 28, tall: 134 };
