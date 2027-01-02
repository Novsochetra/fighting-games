// what each blow of the Pressure King's own body does to a hero (sim/bosses/pressure-king/)
const THROWN = { knockdown: true, hitstop: 8, hitstun: 22, knockAway: true };

export const CLAW_HIT = { ...THROWN, damage: 16, knockback: [2.6, -4.4], hitstop: 10 };
export const DRILL_HIT = { ...THROWN, damage: 15, knockback: [3.2, -4.6] };
