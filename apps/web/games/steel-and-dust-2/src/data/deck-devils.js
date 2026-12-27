// a dust devil that comes at a boat under way, from ahead. It walks the bed, and its crown sweeps the
// deck, no higher than a jump: it draws whoever stands near toward it (never off a deck), and throws
// whoever it reaches
export const DECK_DEVIL = {
  speed: -0.9,
  halfWidth: 22,
  height: 14,
  pull: 0.5,
  pullReach: 72,
  // it comes in from this far beyond the screen, and goes out as far
  out: 44,
  // it grows and thins over this many ticks as it comes and as it is spent
  grow: 24,
  hit: {
    damage: 8,
    knockback: [2.4, -4.2],
    knockdown: true,
    hitstop: 6,
    hitstun: 24,
  },
  hopAhead: 14,
  hopVy: -5.8,
  hopSpeed: 0.9,
};
