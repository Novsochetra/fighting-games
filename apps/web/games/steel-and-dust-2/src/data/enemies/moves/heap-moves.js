import { defineMove } from '../../moves/define-move.js';

const NO_BLOW = { damage: 0, hitbox: null, calm: true };

export const HEAP_MOVES = {
  // up on the pole at `leapAt`, and down on the spot the hero stood on then
  vaultIn: defineMove({
    name: 'Vault In',
    strip: 'vault',
    frames: [46, 6, 26],
    damage: 9,
    hitbox: [-10, -24, 28, 24],
    knockback: [2.6, -2],
    knockdown: true,
    vaults: true,
    plantsAt: 2,
    leapAt: 12,
    frameAt: [0, 5, 12, 15, 20, 29, 37, 46, 56, 68],
  }),
  // away over a hero, or across a breach: up at `vaultAt`, down on the spot he chose
  // (sim/brains/enemy/vault.js) as `active` runs out
  poleHop: defineMove({
    ...NO_BLOW,
    name: 'Pole Hop',
    strip: 'vault',
    frames: [8, 34, 18],
    vaults: true,
    plantsAt: 1,
    vaultAt: 8,
    frameAt: [0, 4, 8, 12, 17, 25, 33, 42, 48, 54],
  }),
  // at the end of an old span: his timber comes down on it `landsAt` ticks into every `stroke`
  beatSpan: defineMove({
    ...NO_BLOW,
    name: 'Beat the Span',
    strip: 'attack',
    frames: [16, 144, 16],
    breaksSpan: true,
    stroke: 24,
    landsAt: 13,
    loopFrames: [2, 5, 6],
    frameAt: [0, 8, 16, 22, 28, 34, 160, 166, 171],
  }),
};
