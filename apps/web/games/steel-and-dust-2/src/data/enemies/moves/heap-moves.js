import { defineMove } from '../../moves/define-move.js';

const NO_BLOW = { damage: 0, hitbox: null, calm: true };

export const HEAP_MOVES = {
  farJab: defineMove({
    name: 'Far Jab',
    frames: [30, 4, 24],
    damage: 7,
    hitbox: [6, -23, 34, 9],
    knockback: [3, 0],
    forward: 1.4,
  }),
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
    frameAt: [0, 6, 12, 14, 17, 20, 23, 26, 29, 34, 39, 46, 56, 68],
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
    frameAt: [0, 4, 8, 10, 13, 16, 19, 22, 25, 30, 35, 42, 49, 55],
  }),
  // no blow stops it once he heaves: step out of its way, and strike as he drags the saw back
  sawHack: defineMove({
    name: 'Saw Hack',
    frames: [32, 5, 34],
    damage: 12,
    hitbox: [0, -34, 34, 32],
    knockback: [4, -3],
    knockdown: true,
    armor: true,
    forward: 1,
  }),
  // on one knee at the end of an old span, a push and a draw of the saw every `stroke`
  sawPost: defineMove({
    ...NO_BLOW,
    name: 'Saw the Span',
    strip: 'saw',
    frames: [16, 150, 14],
    saws: true,
    stroke: 20,
    loopFrames: [2, 5, 5],
    frameAt: [0, 8, 16, 21, 26, 31, 166, 173],
  }),
  thornShove: defineMove({
    name: 'Thorn Shove',
    frames: [30, 5, 26],
    damage: 5,
    hitbox: [2, -34, 22, 32],
    knockback: [4, 0],
    forward: 2,
  }),
};
