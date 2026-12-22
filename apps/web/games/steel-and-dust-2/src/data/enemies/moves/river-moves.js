import { defineMove } from '../../moves/define-move.js';

// the river raiders' blows (types/river-raiders.js): long, and slow enough to be seen coming. The
// vault and the chop leave the ground at `leapAt` and come down on the spot the hero stood on then
export const RIVER_MOVES = {
  fishSpear: defineMove({
    name: 'Fish Spear',
    frames: [20, 4, 24],
    damage: 8,
    hitbox: [6, -22, 28, 9],
    knockback: [2.4, 0],
    forward: 1.8,
  }),
  spearRush: defineMove({
    name: 'Spear Rush',
    frames: [24, 13, 26],
    damage: 9,
    hitbox: [6, -22, 28, 9],
    knockback: [3, -1.5],
    knockdown: true,
    sustain: true,
    forward: 3.2,
  }),
  poleJab: defineMove({
    name: 'Pole Jab',
    frames: [22, 4, 26],
    damage: 8,
    hitbox: [6, -23, 33, 9],
    knockback: [3.2, 0],
    forward: 1.6,
  }),
  poleVault: defineMove({
    name: 'Pole Vault',
    strip: 'vault',
    frames: [44, 6, 24],
    damage: 9,
    hitbox: [-10, -24, 28, 24],
    knockback: [2.6, -2],
    knockdown: true,
    leapAt: 12,
    frameAt: [0, 5, 12, 15, 19, 27, 35, 44, 54, 66],
  }),
  oarSweep: defineMove({
    name: 'Oar Sweep',
    frames: [28, 5, 30],
    damage: 11,
    hitbox: [2, -23, 27, 13],
    knockback: [5, -3],
    knockdown: true,
    forward: 1.6,
  }),
  oarChop: defineMove({
    name: 'Oar Chop',
    strip: 'chop',
    frames: [44, 6, 30],
    damage: 12,
    hitbox: [0, -30, 28, 30],
    knockback: [3, -3],
    knockdown: true,
    leapAt: 20,
    frameAt: [0, 5, 20, 32, 40, 44, 52, 60, 72],
  }),
};
