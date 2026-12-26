import { THUNDERMASTER_TECHNIQUES } from './techniques/thundermaster.js';

// an old master with an iron staff longer than he is tall: slow to start, hard to stand up to, and as
// long on both sides of him as in front. He keeps to his own weapon, so only the sword's moves, which
// his grew from, are ever used
export const THUNDERMASTER_STYLE = {
  name: 'Iron Thunder',
  summary: 'A long iron staff with lightning in it. Slow and heavy, and it hits on both sides.',
  tempo: { startup: 1.12, recovery: 1.02, damage: 1.08, hitstop: 1, reach: 6 },
  moves: {
    L1: { name: 'Staff Swing', hitbox: [2, -34, 32, 26] },
    L2: { name: 'Rising Swing', hitbox: [2, -42, 28, 38] },
    L3: { name: 'Staff Spin', hitbox: [-8, -36, 42, 30] },
    L4: { name: 'Iron Stab', hitbox: [4, -32, 30, 16] },
    L5: { name: 'Sky Breaker' },
    LLK: { name: 'Storm Lift' },
    // his first two heavies keep a raider on his feet and near, in reach of what follows
    K1: { name: 'Mountain Slam', hitbox: [2, -42, 34, 42], knockback: [1.2, 0] },
    K2: {
      name: 'Whirling Staff',
      hitbox: [-28, -40, 50, 40],
      knockback: [0.6, 0],
      knockdown: false,
      finalKnockback: [0.8, 0],
      sprite: ['staff_whirl', 1],
      cycle: [1, 4],
      cycleTicks: 3,
      settle: 5,
    },
    K3: { name: 'Thunder Sweep', hitbox: [2, -42, 30, 40], waveDamage: 0, damage: 14 },
    C1: { name: 'Iron Rush' },
    C2: {
      name: 'Earth Thunder',
      hitbox: [2, -42, 36, 42],
      waveDamage: 0,
      shockwave: true,
      shockSprite: 'thundermasterShock',
    },
    UK: { name: 'Cloud Splitter' },
    UL: { name: 'Lifting Staff' },
    DA: { name: 'Running Swing', hitbox: [2, -36, 32, 28] },
    DL: { name: 'Ankle Breaker' },
    AL: { name: 'Air Swing' },
    AL2: { name: 'Air Lift' },
    AL3: {
      name: 'Air Spin',
      hitbox: [-28, -50, 50, 44],
      sprite: ['sky_spin', 1],
      cycle: [1, 6],
      cycleTicks: 2,
      settle: 7,
    },
    AK: { name: 'Hammer of Rain' },
    ADK: { name: 'Lightning Rod' },
    ADL: { name: 'Pole Vault' },
  },
  techniques: THUNDERMASTER_TECHNIQUES,
  tryCombos: [
    'K J: Thunder Lance, a long lunge with a spear of lightning at the tip',
    'K K J: Storm Wheel, he swings round his staff and kicks on both sides',
    'J J J J J, hold ↑ to follow, Air J J J, then Air K J: Falling Thunder',
    'Hold K to max: Earth Thunder, a slam that sends a shock down the road both ways',
  ],
};
