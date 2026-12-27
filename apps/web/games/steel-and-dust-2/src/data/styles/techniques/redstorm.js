import { defineMove, normalizeMoves } from '../../moves/define-move.js';
import { DIVE, LIFT, SPIN, THRUST } from '../technique-poses.js';

// the second half of Pull and Kick: the chain comes in through its startup (sim/fighters/reel.js), and
// the kick lands on whoever it brought. It answers to the same input, so it goes by the same id
const { S1: HOOK_KICK } = normalizeMoves({
  S1: defineMove({
    name: 'Pull and Kick',
    frames: [14, 5, 18],
    damage: 12,
    hitbox: [-4, -40, 32, 36],
    knockback: [6.4, -3.4],
    knockdown: true,
    reelsIn: true,
    sprite: ['hook_kick', 1],
    ...THRUST,
  }),
});

export const REDSTORM_TECHNIQUES = {
  S1: defineMove({
    name: 'Pull and Kick',
    frames: [16, 7, 18],
    damage: 5,
    hitstun: 40,
    hitbox: [4, -36, 76, 24],
    knockback: [0, 0],
    reel: HOOK_KICK,
    sprite: ['hook_pull', 7],
    settle: 8,
    ...THRUST,
  }),
  S2: defineMove({
    name: 'Red Whirl',
    frames: [10, 28, 12],
    damage: 4,
    hitbox: [-34, -26, 68, 26],
    knockback: [0.4, 0],
    forward: 1.4,
    multiHit: 7,
    knockdown: true,
    finalKnockback: [3, -3.8],
    sprite: ['red_whirl', 4],
    cycle: [4, 8],
    cycleTicks: 3,
    settle: 9,
    ...SPIN,
  }),
  S3: defineMove({
    name: 'Storm Rise',
    frames: [8, 24, 16],
    damage: 4,
    // the hook swings right round him, so it takes up those behind him too
    hitbox: [-36, -58, 72, 58],
    knockback: [0.3, -4.2],
    launch: true,
    jumpCancel: true,
    multiHit: 6,
    climb: [0.4, -2],
    finalKnockback: [2, -5.4],
    sprite: ['storm_rise', 2],
    cycle: [2, 13],
    cycleTicks: 2,
    settle: 14,
    ...LIFT,
  }),
  AS: defineMove({
    name: 'Diving Hook',
    frames: [8, 40, 16],
    damage: 13,
    hitbox: [-4, -30, 32, 32],
    knockback: [4.4, -3.6],
    knockdown: true,
    dive: [3.6, 4.4],
    sprite: ['diving_hook', 2],
    settle: 3,
    ...DIVE,
  }),
};
