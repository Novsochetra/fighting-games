import { defineMove } from '../../moves/define-move.js';
import { beating } from './krut-timing.js';

export const KRUT_STOOP_MOVES = {
  // up out of sight ...
  krutRise: defineMove({
    name: 'Stoop',
    frames: [18, 28, 1],
    damage: 0,
    hitbox: null,
    calm: true,
    armor: true,
    roams: true,
    asStone: [32, 48],
    vanish: [32, 48],
    strip: 'gale',
    legs: [{ from: 16, until: 46, to: 'sky', springs: true }],
    wingBeats: [14, 26],
    then: 'krutStoop',
    frameAt: [0, 14, 18, 24, 28],
    frameOrder: [0, 1, 2, 3, 2],
  }),
  // ... a shadow draws in under the hero, wide and then small, and he drops on it
  krutStoop: defineMove({
    name: 'Stoop',
    frames: [80, 1, 1],
    damage: 0,
    hitbox: null,
    calm: true,
    armor: true,
    quiet: true,
    continues: true,
    roams: true,
    asStone: [0, 66],
    vanish: [0, 66],
    strip: 'stoop',
    stoop: { marksAt: 2, dropsAt: 64, landsAt: 80, still: 34 },
    then: 'krutLand',
    ...beating([0, 1, 2], 27, 82),
  }),
  // he strikes as he lands, then stays down a long moment, wings spread low: every blow tells twice
  krutLand: defineMove({
    name: 'Stoop',
    frames: [0, 8, 124],
    damage: 15,
    hitbox: [-20, -34, 40, 34],
    knockback: [3.2, -3.6],
    knockdown: true,
    quiet: true,
    continues: true,
    exposed: true,
    strip: 'land',
    landsHardAt: 0,
    ...beating([0, 1, 2, 3, 2, 1, 2, 3, 2, 1, 2], 12, 132),
  }),
};
