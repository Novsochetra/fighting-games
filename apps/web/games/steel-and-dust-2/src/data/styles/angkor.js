import { ANGKOR_TECHNIQUES } from './techniques/angkor.js';

// a royal guard with one long gold dav: every blow is the blade's, long and hard, and light follows
// it. He keeps to his own sword, so only the sword's moves, which his grew from, are ever used
export const ANGKOR_STYLE = {
  name: 'Royal Guard',
  summary: 'One long gold sword. Long, hard cuts, and pale gold light follows each one.',
  tempo: { startup: 0.9, recovery: 0.85, damage: 1.1, hitstop: -1, reach: 4 },
  moves: {
    L1: { name: 'Gate Cut', startup: 4, hitbox: [2, -44, 34, 40] },
    L2: { name: 'Rising Cut', hitbox: [2, -50, 32, 44] },
    L3: { name: 'Level Turn', hitbox: [-26, -32, 54, 22] },
    L4: { name: 'Straight Thrust', hitbox: [4, -30, 42, 14] },
    L5: { name: 'Temple Climb' },
    LLK: { name: 'Sun Rise' },
    K1: { name: 'Stone Splitter', armor: true, hitbox: [0, -50, 40, 50] },
    K2: {
      name: 'Twin Turn',
      active: 14,
      hitbox: [-30, -36, 60, 30],
      sprite: ['dav_whirl', 2],
      cycle: [2, 6],
      cycleTicks: 2,
      settle: 7,
    },
    // it throws nobody, or the needles after it would find no one
    K3: {
      name: 'Sky Opener',
      hitbox: [2, -50, 34, 50],
      waveDamage: 0,
      damage: 14,
      knockback: [1.6, 0],
      knockdown: false,
    },
    C1: { name: 'Long Road', hitbox: [0, -36, 54, 26], sprite: ['dav_rush', 2], settle: 3 },
    C2: { name: 'Great Split', hitbox: [0, -54, 44, 54] },
    UK: { name: 'Sun Lift' },
    UL: { name: 'Sun Climb' },
    DA: { name: 'Running Cut', hitbox: [2, -44, 34, 40] },
    DL: { name: 'Low Reap', hitbox: [0, -14, 36, 14], sprite: ['low_sweep', 2] },
    AL: { name: 'Air Cut', hitbox: [0, -40, 34, 38] },
    AL2: { name: 'Air Rising Cut', hitbox: [0, -44, 32, 38] },
    AL3: {
      name: 'Air Wheel',
      hitbox: [-24, -44, 48, 44],
      sprite: ['dav_roll', 1],
      cycle: [1, 5],
      cycleTicks: 2,
      settle: 6,
    },
    AK: { name: 'Falling Cut', hitbox: [0, -40, 32, 44] },
    ADK: { name: 'Straight Down' },
    ADL: { name: 'Point Drop' },
  },
  techniques: ANGKOR_TECHNIQUES,
  tryCombos: [
    'K J: Golden Line, he rushes in behind one great cut',
    'K K J: Blade Storm, rings of gold that cut on both sides',
    'J J J J J, hold ↑ to follow, Air J J J, then Air K J: Falling Wheel',
    'K K K J: Hundred Needles, many quick thrusts, then one long one',
  ],
};
