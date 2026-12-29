import { defineMove } from '../../moves/define-move.js';

const NO_HIT = { damage: 0, hitbox: [0, 0, 0, 0], knockback: [0, 0] };

// the Smoke Carrier's three acts (types/smoke-carrier.js). The pot goes round on its cord faster and
// faster before it flies, the cloud creeps while the fan sweeps twice, and his push is weak. The
// two that only move smoke are `calm`, told by his pot's ember, and `braced` against the bats' wind
export const SMOKE_MOVES = {
  smokeLob: defineMove({
    name: 'Smoke Pot',
    strip: 'lob',
    frames: [46, 4, 32],
    ...NO_HIT,
    smokePot: true,
    calm: true,
    braced: true,
    frameAt: [0, 8, 16, 24, 30, 35, 40, 46, 56, 68],
  }),
  smokeFan: defineMove({
    name: 'Fan the Smoke',
    strip: 'fan',
    frames: [24, 18, 22],
    ...NO_HIT,
    creep: true,
    calm: true,
    braced: true,
    strokes: [24, 40],
    frameAt: [0, 4, 10, 20, 24, 28, 32, 36, 40, 50, 58],
  }),
  smokeShove: defineMove({
    name: 'Fan Push',
    strip: 'shove',
    frames: [18, 4, 24],
    damage: 4,
    hitbox: [4, -22, 18, 18],
    knockback: [3.4, 0],
    forward: 1.2,
    frameAt: [0, 6, 16, 18, 22, 30, 38],
  }),
};
