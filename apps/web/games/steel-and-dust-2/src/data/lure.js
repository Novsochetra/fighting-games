// her light on the road: a pale light that wants to be followed
export const LURE = {
  // she goes no further than `ahead` of the first hero, in sight at the screen's edge. Nearer than
  // `shy` she minds him and slips away, the quicker the nearer he comes to `near`, and he never gets
  // nearer than `least`, however fast he is
  ahead: 190,
  shy: 180,
  near: 110,
  least: 80,
  // at a stop she waits till he is this near, and this long (ticks) where the stop names no reason
  meet: 150,
  rest: 30,
  // a stop's own loot and stones lie within `about` of it; `past` it, he has left them behind
  about: 56,
  past: 60,
  // w a tick: as she hangs back, as she glides, as she slips away from him, and as she goes out
  slow: 0.3,
  glide: 1.9,
  flight: 5.2,
  going: 0.6,
  // she takes this share of a new pace a tick, and changes it by no more than `turn`
  ease: 0.09,
  turn: 0.24,
  // never lower than this over the ground
  clear: 14,
  // ticks to kindle, and to go through the wall at her way out
  kindle: 50,
  passing: 40,
  // to step behind what stands in a zone, or out before it
  steps: 24,
  // where she was, a spot every other tick
  trail: 26,
};

// at a stop where she is there to be seen (`until: 'fright'`) she waits till so many raiders have run
// from her and a moment longer, or till so long after the next wave has come
export const LURE_FRIGHT = { raiders: 2, lingers: 40, after: 300 };

// lamps within `lamps` of her burn low, and are over it for good once she is past `leaves`; a raider
// within `sight` may run
export const LURE_REACH = { lamps: 90, leaves: 140, sight: 70 };

// her light far down in a fallen bay: how close to the bay a hero comes, and how far over it, for it to
// kindle, so far in from the wall it comes out of. It keeps up to `lead` before him and waits there for
// him, drifting where he stands and going with him as he runs; near the far wall it lingers, then goes in
export const LURE_BELOW = {
  edge: 130,
  over: 24,
  inset: 22,
  lead: 55,
  drift: 0.55,
  keepsUp: 2.8,
  lingers: 0.3,
  slowsFrom: 80,
  kindle: 40,
  fade: 34,
};

// an ordinary raider who sees her may break and run
export const SPOOKED = {
  chance: 1 / 3,
  // of one wave
  most: 2,
  // he starts back from her this long, slower and slower, then runs as hard as a hero does, whatever
  // his own walk
  start: 14,
  recoil: 0.9,
  speed: 2.4,
  // half of what a raider beaten is worth
  score: 150,
  // stopped by a wall or a fence this long, he comes to his senses
  stuck: 45,
};
