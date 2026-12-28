import { REDSTORM_PULLS } from './redstorm-pull.js';
import { REDSTORM_TECHNIQUES } from './techniques/redstorm.js';

// a street fighter with a hook on a chain: the reach of a spear and the edge of a sword. He strikes
// from outside a raider's reach and drags in whoever stays there. He keeps to his own weapon, so only
// the sword's moves, which his grew from, are ever used
export const REDSTORM_STYLE = {
  name: 'Crimson Chain',
  summary: 'A hook on a long chain. Pulls raiders to his feet, then he picks how to finish them.',
  tempo: { startup: 0.8, recovery: 0.85, damage: 1, hitstop: -2, reach: 5 },
  moves: {
    L1: { name: 'Hook Slash' },
    L2: { name: 'Hook Upcut', hitbox: [4, -38, 22, 28] },
    L3: { name: 'Hook Spin' },
    L4: REDSTORM_PULLS.L4,
    DL: REDSTORM_PULLS.DL,
    L5: { name: 'Rising Hook' },
    LLK: { name: 'Red Dragon' },
    // his first two heavies keep a raider on his feet and near, in reach of the whirl or the rip
    K1: { name: 'Reaper', knockback: [1.2, 0] },
    K2: {
      name: 'Hook Cyclone',
      hitbox: [-28, -40, 58, 40],
      knockback: [0.6, 0],
      knockdown: false,
      finalKnockback: [0.8, 0],
      cycle: [1, 4],
      cycleTicks: 3,
      settle: 5,
    },
    K3: { name: 'Hook Rip', hitbox: [2, -40, 30, 38], waveDamage: 0, damage: 14 },
    C1: {
      name: 'Chain Throw',
      startup: 12,
      active: 6,
      recovery: 20,
      forward: 0,
      afterimages: false,
      hitbox: [6, -36, 70, 22],
      sprite: ['hook_pull', 7],
      settle: 8,
    },
    C2: {
      name: 'Red Cyclone',
      active: 24,
      recovery: 18,
      damage: 7,
      hitbox: [-36, -34, 68, 34],
      knockback: [0.6, -1],
      finalKnockback: [5, -4.6],
      multiHit: 6,
      waveDamage: 0,
      sprite: ['red_whirl', 4],
      cycle: [4, 8],
      cycleTicks: 3,
      settle: 9,
    },
    UK: { name: 'Sky Hook' },
    UL: { name: 'Red Moon' },
    DA: { name: 'Dash Hook' },
    AL: { name: 'Air Hook' },
    AL3: { name: 'Air Spin', cycle: [1, 4], cycleTicks: 3 },
    AK: { name: 'Meteor Hook' },
    ADK: { name: 'Hook Plunge' },
    ADL: { name: 'Pogo Hook' },
  },
  techniques: REDSTORM_TECHNIQUES,
};
