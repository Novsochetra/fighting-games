import { defineMove } from '../../moves/define-move.js';

const NO_HIT = { damage: 0, hitbox: [0, 0, 0, 0], knockback: [0, 0] };

// the quarry raiders' blows (types/quarry-raiders.js). `scrapes` are [tick, how far ahead] of the
// saw's end on the floor, `skids` the ticks a sliding foot throws dust, `sawGlint` the tell
export const QUARRY_MOVES = {
  sawJab: defineMove({
    name: 'Saw Jab',
    frames: [18, 4, 20],
    damage: 7,
    hitbox: [4, -18, 22, 9],
    knockback: [2.4, 0],
    forward: 1.6,
  }),
  // low along the floor: a jump clears it, and a shield does not
  sawSweep: defineMove({
    name: 'Saw Sweep',
    strip: 'sweep',
    frames: [30, 6, 28],
    damage: 10,
    hitbox: [-2, -11, 30, 11],
    knockback: [3, -2.6],
    knockdown: true,
    low: true,
    forward: 1.4,
    frameAt: [0, 4, 9, 16, 30, 34, 39, 46, 54, 60],
    scrapes: [
      [10, -15],
      [17, -16],
      [24, -16],
      [30, -4],
      [32, 8],
      [34, 17],
    ],
  }),
  sawLunge: defineMove({
    name: 'Saw Lunge',
    strip: 'lunge',
    frames: [36, 12, 30],
    damage: 11,
    hitbox: [4, -22, 24, 10],
    knockback: [3.4, -2.4],
    knockdown: true,
    sustain: true,
    forward: 2.8,
    frameAt: [0, 6, 14, 26, 32, 36, 44, 50, 60, 70],
    sawGlint: { at: 16, ahead: 3, up: 33 },
    skids: [36, 40, 46, 50],
  }),
  hookStrike: defineMove({
    name: 'Loading Hook',
    frames: [28, 5, 30],
    damage: 11,
    hitbox: [4, -26, 22, 24],
    knockback: [3, -1.4],
    forward: 1.6,
  }),
  cratePush: defineMove({
    name: 'Crate Push',
    strip: 'push',
    frames: [26, 8, 30],
    damage: 6,
    hitbox: [6, -28, 20, 26],
    knockback: [5.5, -2],
    knockdown: true,
    forward: 2.4,
  }),
  stoneToss: defineMove({
    name: 'Stone Sack',
    strip: 'toss',
    frames: [36, 1, 30],
    ...NO_HIT,
    projectile: 'stoneSack',
  }),
  // not a blow: what he does as the crate comes apart in his hands
  crateReel: defineMove({
    name: 'Crate Broken',
    strip: 'reel',
    frames: [44, 1, 0],
    ...NO_HIT,
    hitbox: null,
    frameAt: [0, 6, 14, 22, 30, 40],
  }),
  barePunch: defineMove({
    name: 'Bare Fist',
    frames: [16, 4, 18],
    damage: 8,
    hitbox: [4, -26, 22, 10],
    knockback: [2.8, 0],
    forward: 1.8,
  }),
  bareShove: defineMove({
    name: 'Shoulder Charge',
    strip: 'shove',
    frames: [26, 12, 28],
    damage: 10,
    hitbox: [2, -28, 18, 24],
    knockback: [4.5, -2.6],
    knockdown: true,
    forward: 2.6,
  }),
};
