// a dressed stone slung from a gantry over a lane: it is hauled back out of a man's reach, swings
// through twice hard enough to fell whoever it meets, raider or hero, and comes to hang still again
export const SWING_BLOCK = {
  // one beat in ticks
  rest: 190,
  haul: 56,
  swing: 250,
  // how far back in degrees, how long there and back takes, how soon it dies down
  back: 50,
  period: 84,
  fade: 90,
  // it fells nobody once it runs slower than this many degrees a tick
  fells: 1.3,
  // the pulley over the floor, the rope down to the stone's middle, and the stone
  pulley: 66,
  length: 40,
  halfWidth: 22,
  halfHeight: 10,
};

export const SWING_BLOW = {
  raider: { damage: 30, knockback: [3.2, -3], knockdown: true, hitstop: 8, hitstun: 28 },
  hero: { damage: 12, knockback: [2.8, -2.8], knockdown: true, hitstop: 8, hitstun: 24 },
};
