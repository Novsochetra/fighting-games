import { defineMove } from '../../moves/define-move.js';

// the wall soldiers' blows (types/wall-soldiers.js), each on a timeline of its own strip: a long
// wind-up to read, the blow, and a slow way out of it while he is open. What a blade leaves in the
// air is drawn in the frames
export const WALL_MOVES = {
  stoneThrust: defineMove({
    name: 'Stone Thrust',
    strip: 'attack',
    frames: [30, 5, 30],
    damage: 9,
    hitbox: [6, -25, 29, 10],
    knockback: [2.8, 0],
    forward: 1.4,
    frameAt: [0, 5, 12, 21, 27, 30, 35, 40, 48, 57],
  }),
  stoneSweep: defineMove({
    name: 'Stone Sweep',
    strip: 'sweep',
    frames: [36, 8, 32],
    damage: 11,
    hitbox: [2, -40, 32, 36],
    knockback: [3.4, -2.6],
    knockdown: true,
    forward: 1,
    frameAt: [0, 7, 16, 33, 36, 39, 42, 45, 58, 67],
  }),
  stoneMace: defineMove({
    name: 'Stone Mace',
    strip: 'attack',
    frames: [38, 5, 36],
    damage: 12,
    hitbox: [2, -36, 20, 28],
    knockback: [3.2, -2],
    knockdown: true,
    forward: 2.2,
    frameAt: [0, 6, 14, 24, 35, 38, 43, 50, 60, 71],
  }),
  stoneShove: defineMove({
    name: 'Shield Shove',
    strip: 'shove',
    frames: [32, 11, 32],
    damage: 8,
    hitbox: [2, -32, 18, 30],
    knockback: [5, -2.4],
    knockdown: true,
    sustain: true,
    forward: 2.1,
    frameAt: [0, 7, 18, 32, 36, 43, 52, 64],
  }),
  wallBeat: defineMove({
    name: 'Wall Beat',
    strip: 'attack',
    frames: [24, 4, 30],
    damage: 0,
    hitbox: null,
    calm: true,
    drumBeat: { at: 24, taps: [41, 52] },
    frameAt: [0, 8, 17, 24, 29, 35, 41, 47],
  }),
};
