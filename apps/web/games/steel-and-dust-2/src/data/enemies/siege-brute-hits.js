// his blows come with painted light of their own, so no ring is drawn round who they strike
export const OWN_LIGHT = { hasOwnLight: true };
const THROWN = { ...OWN_LIGHT, knockdown: true, hitstop: 8, hitstun: 22, knockAway: true };

export const HAMMER_HIT = { ...THROWN, damage: 15, knockback: [3, -3.6] };
export const RUN_HIT = { ...THROWN, damage: 14, knockback: [3.8, -3.8] };
export const CRUSH_HIT = { ...THROWN, damage: 16, knockback: [3.2, -4.4], hitstop: 10 };
