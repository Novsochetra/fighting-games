import { defineMove } from '../../moves/define-move.js';

// the Kite Lord's last stand in the Storm Djinn's body: no lightning in a clear sunset sky, but the
// wind he rides raised as three dust devils at once, his armor up while he calls them
export const KHLENG_MOVES = {
  kiteGale: defineMove({
    name: 'Kite Gale',
    frames: [60, 6, 40],
    damage: 0,
    hitbox: null,
    strip: 'dustDevil',
    devils: 3,
    armor: true,
    bossUltimate: true,
    frameAt: [0, 10, 22, 36, 60, 66, 80, 92],
  }),
};
