// it stings and lets go before the next one is there, and never knocks a hero down out of its way
const BRICK_HIT = { knockback: [1.6, -0.6], hitstop: 4, hitstun: 10 };
// a ripe fig only makes him flinch
const FIG_HIT = { knockback: [0.9, 0], hitstop: 3, hitstun: 7 };

// what the raiders of Sambor Prei Kuk throw, read with the lions' in sambor-rules.js
export const SAMBOR_RAIDER_RULES = {
  brick: {
    range: 300,
    area: (shot) => ({ x: shot.x - 4, y: shot.y - 4, width: 8, height: 8 }),
    hit: BRICK_HIT,
    enemyWeapon: 'hammer',
  },
  figFruit: {
    range: 260,
    area: (shot) => ({ x: shot.x - 3, y: shot.y - 3, width: 6, height: 6 }),
    hit: FIG_HIT,
    enemyWeapon: 'none',
  },
};
