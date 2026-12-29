// what each blow of the Gravity Warden's own body does to a hero (sim/bosses/gravity-warden/strikes.js)
const THROWN = { knockdown: true, hitstop: 7, hitstun: 22, knockAway: true };

export const HAMMER_HIT = { ...THROWN, damage: 14, knockback: [2.6, -4.2], hitstop: 9 };
export const TWIN_HIT = { ...THROWN, damage: 17, knockback: [2.8, -4.6], hitstop: 10 };
export const SWEEP_HIT = { ...THROWN, damage: 13, knockback: [3.6, -3.4], knockAway: false };
export const RING_HIT = { ...THROWN, damage: 15, knockback: [4, -4], hitstop: 8 };
