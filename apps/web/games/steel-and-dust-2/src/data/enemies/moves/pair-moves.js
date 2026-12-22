import { defineMove } from '../../moves/define-move.js';
import { lionRoar } from './singha-moves.js';

// none of these is a blow, so none has a wind-up to warn of: no "!", no red wash
const quietMove = (spec) => defineMove({ damage: 0, hitbox: null, quiet: true, ...spec });

// a spring from where it stands to a spot the director picked (singha.js `takeOff`)
const bound = (spec) =>
  quietMove({
    name: 'Bound',
    frames: [0, 40, 8],
    armor: true,
    strip: 'pounce',
    frameAt: [0, 4, 8, 12, 18, 25, 33, 40, 44],
    frameOrder: [1, 2, 3, 4, 5, 6, 8, 9, 11],
    ...spec,
  });

// stone is out of every blow's reach from the tick the grey closes over it until it cracks open
const STONE = { closes: 24, wakes: 900, cracks: 10 };

// the moves the director calls the two lions to (sim/bosses/pair-orders.js), and those no lion picks:
// asleep, waking, stunned and spent
export const PAIR_MOVES = {
  // with the Watcher overhead the wave is not to be jumped on the spot (pair-orders.js `leap`)
  lionCall: lionRoar({ roar: { warnAt: 6, rings: [42, 52, 62], text: 'Move!' } }),
  lionBound: bound({ flight: { span: [12, 40], arc: 40, goal: 'spot' } }),
  // onto its plinth, to turn to stone there
  lionClimb: bound({
    name: 'Climb',
    frames: [0, 48, 1],
    flight: { span: [12, 40], arc: 40, goal: 'spot' },
    perched: [40, 49],
    then: 'lionStone',
  }),
  // from one end of the terrace to the other, low and level, both at once: where they meet, one jump
  // clears the two of them
  lionCross: defineMove({
    name: 'Crossing Pounce',
    frames: [46, 34, 30],
    damage: 14,
    hitbox: [-14, -16, 38, 16],
    knockback: [3, -3.6],
    knockdown: true,
    armor: true,
    strip: 'pounce',
    lane: 162,
    flight: { span: [46, 80], arc: 6, goal: 'spot' },
    crosses: 63,
    landsAt: 80,
    frameAt: [0, 9, 18, 30, 42, 48, 58, 72, 80, 88, 100],
    frameOrder: [0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11],
  }),
  // the grey climbs over it (0-5), and it cracks open again as its turn ends
  lionStone: quietMove({
    name: 'Stone Turn',
    frames: [0, STONE.wakes + 1, 34],
    armor: true,
    strip: 'stone',
    perched: [0, STONE.wakes + 35],
    sitsAt: STONE.closes,
    stirsAt: STONE.wakes + 1,
    asStone: [STONE.closes, STONE.wakes + 1 + STONE.cracks],
    frameAt: [0, 5, 10, 15, 20, 25, 901, 908, 915, 922, 929],
    frameOrder: [0, 1, 2, 3, 4, 5, 4, 3, 2, 1, 0],
  }),
  lionAsleep: quietMove({
    name: 'Asleep',
    frames: [0, 10000, 1],
    strip: 'stone',
    perched: [0, 10001],
    asStone: [0, 10001],
    frameAt: [0],
    frameOrder: [5],
  }),
  lionWake: quietMove({
    name: 'Waking',
    frames: [0, 41, 14],
    armor: true,
    strip: 'stone',
    perched: [0, 55],
    stirsAt: 4,
    asStone: [0, 14],
    frameAt: [0, 14, 22, 30, 38, 46],
    frameOrder: [5, 4, 3, 2, 1, 0],
  }),
  // a pier brought down on it: pinned under the rubble, seeing stars, open to every blow
  lionStunned: quietMove({
    name: 'Stunned',
    frames: [0, 170, 10],
    exposed: true,
    strip: 'dazed',
    stars: { every: 16, ahead: 11, up: 35 },
    loopFrames: [0, 3, 10],
    frameAt: [0, 170],
    frameOrder: [0, 3],
  }),
  lionSpent: quietMove({
    name: 'Spent',
    frames: [0, 120, 20],
    exposed: true,
    strip: 'dazed',
    stars: { every: 20, ahead: 11, up: 35 },
    loopFrames: [0, 3, 12],
    frameAt: [0, 120],
    frameOrder: [0, 3],
  }),
};
