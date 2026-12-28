// the fire each of his moves leaves, by the strip it is drawn in: a `sweep` of painted fire behind the
// limb that strikes, `ahead` of his feet and `up` from them (`turned` over for a blow that comes down,
// and swung again every `again` ticks of a spin); `shadows` of his own body in `shadowFrame` where his
// own frame has a smear or a crash painted on it; and a `burst` where the blow lands. All of it is
// drawn behind him, so his body always shows. A `dash` leaves a shadow `every` so many ticks
const QUICK = 'bokatorBurst';
const HEAVY = 'bokatorHit';

const kick = (ahead, up) => ({ sprite: 'bokatorSweep', ahead, up });
const quickKick = (ahead, up) => ({ sprite: 'bokatorSweepSmall', ahead, up });
const flat = (ahead, up) => ({ sprite: 'bokatorRing', ahead, up });
const rise = (ahead) => ({ sprite: 'bokatorRise', ahead, up: 0 });
const fist = (ahead, up) => ({ sprite: 'bokatorFist', ahead, up });
const quickFist = (ahead, up) => ({ sprite: 'bokatorFistSmall', ahead, up });
const falling = (sweep) => ({ ...sweep, turned: true });

// punch, punch, knee, kick, back kick: fire on every other one, so that each has died as the next is lit
const RUSH = [{}, null, quickKick(20, 21), null, quickKick(27, 19)];

const BARE_HANDS = {
  straight_fist: { sweep: quickFist(25, 21), burst: QUICK },
  shin_kick: { sweep: quickKick(25, 18), burst: QUICK },
  body_knee: { sweep: quickKick(20, 21), burst: QUICK },
  back_kick: { sweep: kick(27, 22), burst: HEAVY },
  flying_knee: { sweep: rise(6), burst: HEAVY },
  head_kick: { sweep: kick(28, 28), burst: HEAVY },
  tornado_kick: { sweep: { ...flat(31, 28), again: 5, turns: [{}, {}, {}] }, burst: QUICK },
  flying_fist: { sweep: fist(34, 20), burst: HEAVY },
  fist_rush: { sweep: { ...quickFist(25, 21), again: 3, turns: RUSH }, burst: QUICK },
  rising_fist: { sweep: rise(4), burst: HEAVY },
  sky_kick: { sweep: rise(4), burst: QUICK },
  dash_knee: { sweep: kick(22, 24), burst: HEAVY },
  floor_sweep: { sweep: flat(30, 6), burst: QUICK },
  air_knee: { sweep: quickKick(24, 26), burst: QUICK },
  air_fist: { sweep: quickFist(27, 26), burst: QUICK },
  air_kick: { sweep: kick(30, 23), burst: QUICK },
  heel_drop: { sweep: falling(kick(22, 18)), burst: HEAVY },
};

// the strips he strikes in with a weapon in hand share these with his two elbows, his push kick and
// his dive
const ANY_WEAPON = {
  slash1: { sweep: quickKick(16, 22), burst: QUICK },
  slash2: { sweep: quickKick(16, 20), burst: QUICK },
  spin_slash: { shadowFrame: ['spin_slash', 4], sweep: { ...quickKick(18, 24), again: 6 } },
  thrust: { sweep: kick(22, 22), burst: HEAVY },
  rising_dragon: { shadowFrame: ['rising_dragon', 3], sweep: rise(4), burst: HEAVY },
  cleave: { sweep: falling(kick(19, 22)), burst: HEAVY },
  air_slash: { sweep: quickKick(16, 20), burst: QUICK },
  air_rising_cut: { sweep: quickKick(18, 25), burst: QUICK },
  meteor_slash: { shadowFrame: ['meteor_slash', 2], sweep: falling(kick(17, 20)), burst: HEAVY },
  plunge: { shadows: true, shadowFrame: ['plunge', 1], burst: QUICK },
};

export const BOKATOR_FIGHT_TRAIL = {
  shadowEvery: 3,
  shadowLife: 9,
  dash: { every: 4 },
  moves: {},
  strips: { ...BARE_HANDS, ...ANY_WEAPON },
};
