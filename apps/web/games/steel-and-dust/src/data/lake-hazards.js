export const DRIFT_LOG = {
  speed: -0.7,
  first: 300,
  every: 520,
  // it strikes feet on a deck: whoever has jumped clear of its top lets it pass under
  halfWidth: 38,
  height: 14,
  bob: 1.5,
  bobRate: 0.09,
  hero: {
    damage: 10,
    knockback: [2.8, -2.6],
    knockAway: true,
    hitstop: 6,
    hitstun: 22,
  },
  sweepBonus: 150,
};

export const FENCE = {
  halfWidth: 8,
  // further past the stakes than any step, dash or knockback carries a fighter in one tick
  reach: 24,
  hits: 3,
  // a blow is counted once, however long its swing lasts
  cooldown: 10,
  shake: 8,
};

// `frame` is the whole one in breakables.png; the broken one follows it
export const BREAKABLE_KINDS = {
  jar: { frame: 0, hits: 1, halfWidth: 9, height: 26, loot: ['coin', 'coin', 'coin'] },
  crate: { frame: 2, hits: 1, halfWidth: 15, height: 24, loot: ['apple', 'coin', 'coin'] },
  basket: { frame: 4, hits: 1, halfWidth: 15, height: 22, loot: ['coin', 'coin', 'apple'] },
  barrel: { frame: 6, hits: 2, halfWidth: 9, height: 22, loot: ['coin', 'coin', 'coin', 'gem'] },
};

export const BREAKABLE = { cooldown: 10, shake: 8, score: 50 };

export const FALLING_PLANKS = {
  width: 64,
  shake: 40,
  fall: 0.25,
  gone: 60,
  fallBonus: 200,
};

export const GYRO = {
  // clear of the HUD along the top
  y: 70,
  speed: 1.3,
  first: 700,
  every: 900,
  bombs: 3,
  // the first bomb waits until it is `inset` onto the screen
  bombEvery: 46,
  inset: 70,
  rotorTicks: 2,
  halfWidth: 26,
  halfHeight: 20,
  downBonus: 500,
  sinkSpeed: 1.6,
};

export const BOMB = {
  gravity: 0.11,
  halfSize: 7,
  batSpeed: [3.2, -4.6],
  reach: 30,
  rise: 44,
  fireTicks: 54,
  hero: {
    damage: 16,
    knockback: [2.8, -4],
    knockdown: true,
    knockAway: true,
    hitstop: 8,
    hitstun: 26,
  },
  raiderBonus: 150,
};
