// what each blow of the Prism Hunter's own lance and light does to a hero (sim/bosses/prism-hunter/strikes.js)
const THROWN = { knockdown: true, hitstop: 7, hitstun: 22, knockAway: true };

export const THRUST_HIT = { ...THROWN, damage: 16, knockback: [3.2, -3.4], hitstop: 9 };
export const LEAP_HIT = { ...THROWN, damage: 19, knockback: [3, -4.2], hitstop: 10 };
export const LOW_BEAM_HIT = { ...THROWN, damage: 14, knockback: [2.2, -3.2] };
export const HIGH_BEAM_HIT = { ...THROWN, damage: 14, knockback: [2.6, -2.4] };
export const SHOT_HIT = { ...THROWN, damage: 15, knockback: [2.4, -3.2] };
export const CAGE_HIT = { ...THROWN, damage: 15, knockback: [1.2, -3.6] };
