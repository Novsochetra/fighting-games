import { defineMove } from '../../moves/define-move.js';

// the Gong Bearer's three acts (types/gong-bearer.js). The mallet hangs behind his head for a long
// tell; the shove is short and keeps the gong up; the beating is slow, and each tick in `strokes` is
// one stroke on the bronze, so a blow that staggers him before the third stops it
export const GONG_MOVES = {
  gongShove: defineMove({
    name: 'Gong Shove',
    strip: 'push',
    frames: [20, 8, 26],
    damage: 8,
    hitbox: [4, -30, 19, 22],
    knockback: [5.5, 0],
    forward: 2.2,
    guard: true,
    frameAt: [0, 6, 12, 20, 24, 30, 38, 46],
  }),
  gongSwing: defineMove({
    name: 'Mallet Blow',
    strip: 'attack',
    frames: [40, 5, 36],
    damage: 13,
    hitbox: [2, -30, 18, 30],
    knockback: [3, -3],
    knockdown: true,
    forward: 1.4,
    guard: false,
    frameAt: [0, 5, 11, 18, 36, 40, 46, 60, 70],
  }),
  gongBeat: defineMove({
    name: 'Beat the Gong',
    strip: 'beat',
    frames: [30, 84, 30],
    damage: 0,
    hitbox: null,
    guard: false,
    quiet: true,
    strokes: [36, 68, 102],
    frameAt: [0, 14, 36, 42, 50, 68, 76, 86, 102, 110, 122, 134],
  }),
};
