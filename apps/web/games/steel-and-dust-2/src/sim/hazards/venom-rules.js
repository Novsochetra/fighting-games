const VENOM_HIT = { knockback: [1.8, -0.8], hitstop: 4, hitstun: 18 };
const PUDDLE_HIT = { knockback: [0.4, 0], hitstop: 2, hitstun: 10 };

// what the Cobra Queen spits, and the puddles it leaves (shot-rules.js)
export const VENOM_RULES = {
  venom: {
    range: 120,
    area: (shot) => ({ x: shot.x - 4, y: shot.y - 4, width: 8, height: 8 }),
    hit: VENOM_HIT,
    enemyWeapon: 'none',
    breaksOnHit: true,
  },
  glob: {
    range: 300,
    area: (shot) => ({ x: shot.x - 5, y: shot.y - 5, width: 10, height: 10 }),
    hit: VENOM_HIT,
    enemyWeapon: 'none',
    breaksOnHit: true,
  },
  // a puddle burns the feet of whoever stands in it, again every so often, until it dries
  puddle: {
    range: 400,
    area: (shot) => ({ x: shot.x - 16, y: shot.y - 5, width: 32, height: 5 }),
    hit: PUDDLE_HIT,
    enemyWeapon: 'none',
    rehitEvery: 40,
  },
};
