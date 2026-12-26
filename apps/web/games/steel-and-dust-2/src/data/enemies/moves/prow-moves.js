import { defineMove } from '../../moves/define-move.js';

// the Prow Bearer's blows (types/prow-raiders.js): both slow to start. `guard` says how long his
// board stays up through a move: to a tick of the swing, or for the whole of the charge. `drives`
// says how the charge takes a hero along: how far ahead of him, for how long, and how he ends it, and
// at which ticks he puts a foot down (`steps`) and drags the board's end over the ground (`drags`)
export const PROW_MOVES = {
  prowSwing: defineMove({
    name: 'Paddle Swing',
    strip: 'attack',
    frames: [34, 5, 34],
    damage: 11,
    hitstop: 12,
    hitbox: [4, -24, 22, 13],
    knockback: [4, -2],
    knockdown: true,
    forward: 1.6,
    guard: 20,
    splinters: 'wood',
    creakAt: 6,
    mark: { ticks: 20, scale: 2 },
    // the paddle stands behind his head from the twelfth tick: that is the tell. From the 28th it comes
    // up, and over
    frameAt: [0, 5, 11, 28, 32, 34, 39, 46, 57],
  }),
  prowRush: defineMove({
    name: 'Board Charge',
    strip: 'rush',
    frames: [32, 30, 30],
    damage: 8,
    hitbox: [0, -30, 20, 30],
    knockback: [3.4, 0],
    sustain: true,
    forward: 2.7,
    guard: true,
    stampAt: 8,
    drives: {
      ahead: 26,
      ticks: 12,
      foot: 15,
      skid: 0.9,
      shove: 2.4,
      steps: [32, 44, 56],
      drags: [
        [36, 40],
        [44, 48],
        [59, 62],
      ],
    },
    mark: { ticks: 28, scale: 2 },
    frameAt: [0, 5, 13, 16, 19, 22, 25, 28, 32, 36, 40, 44, 48, 52, 56, 59, 62, 82],
    // crouched behind the board he shakes with it until he lets go; then two strides, a foot down, the
    // other knee through and both off the ground
    frameOrder: [0, 1, 2, 1, 2, 1, 2, 3, 4, 5, 6, 3, 7, 6, 4, 5, 8, 9],
  }),
};
