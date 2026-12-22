// a wave marked as an ambush comes in mid-screen instead of walking in from the edges. A drop
// grows its shadow on the road for `warn` ticks while the raider waits overhead (in the canopy
// above the screen, in a tree's crown or on a ledge in sight), then it falls and stomps the spot
// it lands on. A burrow sends a sand mound from the screen's edge after the
// hero for up to `track` ticks, stops it to shake for `rumble`, then bursts the raider up out of it
export const DROP = {
  warn: 66,
  // raiders of one wave fall round the hero this far apart, in turn on either side
  gap: 44,
  fromY: -24,
  // its shadow gathers faint and wide, then draws in and darkens for the last ticks as it gets ready
  ready: 24,
  // leaves are shaken loose this high in the canopy, and another every `leafEvery` ticks
  leafTop: 20,
  leafBottom: 40,
  leafEvery: 4,
  // the leaves the branch throws as it gives way, and the fireflies a night road startles out
  burst: 10,
  fireflies: 5,
  // off a ledge in sight it takes this long to climb on, leaps off this hard, and kicks off this
  // much grit as it goes
  climb: 14,
  leapVy: -2.4,
  grit: 8,
  // raiders on one perch stand at least this far apart; with no room left on any in sight, the
  // next waits its turn on the one soonest free, climbing on this long after the last has leapt
  room: 24,
  turn: 12,
};

export const BURROW = {
  speed: 1.6,
  track: 140,
  rumble: 44,
  // a mound starts this far inside the screen's edge, on alternate sides
  inset: 26,
  eruptTicks: 8,
  eruptDamage: 10,
  hopVy: -3.8,
};

// a raider under the water beside the floor of a wave breathes through a reed: `warn` ticks of it and
// its bubbles, a fish that takes fright `fish` ticks before the end, then he bursts up and comes down
// on the nearest footing: no more than `reach` over the water and `across` from his spot, `clear` of
// its edge each way, the top of his leap `over` it. With no spots of its own to come up at, a wave
// tries these gaps from the hero, and no spot this close to the screen's edge (`margin`) serves
export const SURFACE = {
  warn: 84,
  fish: 30,
  reach: 56,
  across: 44,
  clear: 6,
  landIn: 12,
  over: 24,
  gaps: [-56, 56, -80, 80, -104, 104, -32, 32, -128, 128],
  margin: 20,
  // two divers are never nearer to each other than this
  room: 24,
};

// a raider hidden behind a cover on the road (covers.js) gathers himself once a hero comes within
// `reach` of the cover's middle and leaps out over its top `ready` ticks later; a blow that lands
// on the cover first knocks him out of hiding dazed instead. Once the rest of his wave is down he
// leaps out by himself `alone` ticks later, so a zone never waits on a raider nobody found
export const HIDE = {
  reach: 70,
  ready: 22,
  alone: 90,
  leapVy: -3.4,
  leapVx: 1.3,
  dazedVy: -2.2,
  dazedVx: 0.9,
  // the tell's glints blink this far apart and this often, unless a tell gives its own range
  glintRange: 120,
  glintEvery: 24,
};
