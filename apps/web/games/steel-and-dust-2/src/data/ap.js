// the Ap in numbers. Lengths are world pixels and times ticks; a height is of the middle of her face
// over the ground under her, the point her sheet is hung by (ENEMY_SPRITES.ap)
export const AP_HEIGHT = {
  // her hair's end hangs 16 over the ground, in reach of every standing blow, her face over a jump
  drift: 68,
  swoop: 82,
  // over whatever is under her: lower, and the hair she throws would be cut off by it
  lash: 50,
  wisps: 72,
  stones: 84,
  open: 50,
  caught: 42,
  lights: 74,
};

// what of her body things leave from, in her own units (body-point.js)
export const AP_POINTS = {
  mouth: { ahead: 4.5, up: -5 },
  crown: { ahead: 0, up: 18 },
};

// her face goes no higher than this in the picture, under the hearts of the hero
export const AP_HIGHEST = 83;

// she has gathered whole out of her light at `solid`, and only then the ribbon grows from her chin
export const AP_ARRIVAL = { hidden: 250, comes: 96, card: 264, from: 250, solid: 298 };

export const AP_SWOOP = {
  // she follows her prey with her eyes till so long before she dives
  lock: 14,
  // head height of a hero on their feet
  over: 24,
  dive: 40,
  past: 30,
  climb: 48,
  speed: [2.6, 5.4],
  gain: 0.4,
  // she starts no nearer than this, and as far as the way is open
  gap: [60, 190],
  // she gathers no nearer than this to either side of the picture, or her tell would be out of it;
  // she starts with this much over, to draw back in
  inside: 60,
  draws: 7,
  // so far back again at the very last, and in so many ticks, so that letting go snaps
  recoils: { by: 4, ticks: 6 },
  // her light drags over whatever stands this tall under her
  drags: 40,
};

export const AP_LASH = {
  lock: 12,
  gap: 56,
  reach: 86,
  // the middle of the hair she throws is so far under her face
  under: 28,
  // waist height over the ground her prey stands on
  band: [28, 12],
  life: 12,
  // the end of it is as far out as her hair in the pictures of it, tick for tick
  sweep: 4,
  damage: 12,
  // the next one shows this long before it falls
  shown: 32,
};

export const AP_WISPS = {
  gap: 60,
  flight: 50,
  // so long and so fast it goes straight ahead first
  clears: { ticks: 6, pace: 1.7, eases: 1.3 },
  // high enough to pass over a hero who stands between two of them
  rise: 50,
  damage: 8,
  burst: 14,
  bursts: 4,
  burstLife: 18,
};

export const AP_KINDLE = {
  behind: 22,
  ahead: 40,
  closes: 45,
  from: 50,
  to: 28,
  tall: 62,
  // her light strikes as it flares up, not whoever walks into it after
  flares: 4,
  life: 24,
  damage: 12,
};

export const AP_STONES = {
  every: 22,
  count: 3,
  rise: 45,
  hang: 6,
  fall: 12,
  high: 100,
  half: 13,
  apart: 28,
  damage: 14,
  lies: 30,
};

export const AP_LIGHTS = {
  count: 5,
  wide: 70,
  tall: 25,
  over: 52,
  turn: 0.021,
  follows: 0.9,
  half: 12,
  // a blow from the ground still reaches one at the foot of the ring by the glow under it
  hangs: 18,
  // one false light after another flares, then flies at where her prey stood
  firstDart: 60,
  dartEvery: 60,
  flare: 34,
  dart: 4.4,
  dartFor: 34,
  damage: 8,
};

export const AP_THORNS = {
  off: 9,
  tremble: 1,
  sparksEvery: 16,
  // held or dazed she tears loose once she has lost this share of all her health
  bears: 0.07,
  // and for so many moves after she takes no way that leads over thorns
  wary: 5,
};

// a blow from the ground only reaches the hang of her hair while her face is higher than `low`, and
// costs her this share of itself
export const AP_HAIR = { low: 54, share: 0.5 };

// the bead she ends as: how big its glow is, how long before it sets off her strip shows it, and how long it takes
// to go into the lamp, a little longer than that takes light (`LAMPS.kindle`), so the gate is never dark between
export const AP_BEAD = { wide: 15, shows: 10, goesIn: 20 };

// beaten, she sinks at least this low in the picture, clear of the words over the court, and in the last of her bow
// comes up again to where the point her hair draws in to hangs free of the floor (`clears`)
export const AP_END = {
  ...{ still: 56, shrink: 64, drift: [90, 220], pace: 1.5, rise: 26, under: 130 },
  clears: { height: 54, ticks: [20, 44] },
};

// the name of her great move: so far over the middle of her face, or so far aside of it, and never higher in the
// picture than `top`, from where it rises 12 and still stands 8 under the hearts and the coins
export const AP_CAPTION = { up: 36, aside: 26, side: 8, top: 66, letter: 4 };
