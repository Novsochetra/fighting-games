// what a zone's rising flood does (data/missions/floods.js): how it climbs, and what it does to
// whoever stands in it. Heights are in pixels, times in ticks
export const FLOOD = {
  // ankle-deep, then wading; deeper than `wade` a body is out of its depth
  ankle: 4,
  wade: 12,
  // the share of a step a fighter on his feet gets through the water
  anklePace: 0.85,
  wadePace: 0.67,
  // while a wave is fought the water creeps up to this far under its floor over `patience`, and
  // after that over the floor to the ankles, never deeper while the wave lives
  lip: 2,
  patience: 3600,
  // the level eases to where it is going, no faster and no slower than this a tick
  ease: 0.015,
  fastest: 0.1,
  slowest: 0.02,
  // a boss who yields calls his water up over himself, and it runs off quicker once he is under
  called: { ease: 0.04, fastest: 0.5, slowest: 0.05 },
  drains: { ease: 0.015, fastest: 0.2, slowest: 0.05 },
  // a rise of at least this much sends a surge along the surface first: it starts this far off the
  // screen's left edge, and the water climbs once its crest has passed the heroes
  surgeFrom: 4,
  surgeSpeed: 4.5,
  surgeOff: 60,
  surgePast: 12,
  // a body is set down no higher out of the water than `climb` if it can be, `edge` clear of the
  // footing's end, and is looked for this far each way
  climb: 28,
  edge: 8,
  reach: 260,
  ringOutText: 'Swept off!',
  // a raider whose way in is drowned swims it, this much of him under, no further than this
  swimDepth: 20,
  swimMost: 170,
  // one the hero has outrun by more than this off the screen's edge comes on this fast, so nobody waits
  // for him to walk the length of the road
  outrun: 22,
  hurry: 8,
  // between the zones of a road that is walked, their waters meet in a run this long for each
  // pixel one stands over the other, and no longer than `joinMost` to each side
  joinRun: 3,
  joinMost: 140,
  // how long a splash and a ring last, and how often a wading body leaves a ring
  splashTicks: 20,
  ringTicks: 40,
  ringEvery: 9,
};

// a deck that floats: how fast it goes under a weight it no longer bears and comes up once let go,
// in pixels a tick, and how far under its walking line goes
export const FLOAT = { sinkSpeed: 0.5, riseSpeed: 0.35, under: 18 };
