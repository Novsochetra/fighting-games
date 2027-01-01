// what each blow of the Signal Tyrant's own body does to a hero (sim/bosses/signal-tyrant/strikes.js)
const THROWN = { knockdown: true, hitstop: 7, hitstun: 22, knockAway: true };

export const RAKE_HIT = { ...THROWN, damage: 15, knockback: [3, -3.6], hitstop: 9 };
export const LEAP_HIT = { ...THROWN, damage: 16, knockback: [3.2, -4.4], hitstop: 10 };
