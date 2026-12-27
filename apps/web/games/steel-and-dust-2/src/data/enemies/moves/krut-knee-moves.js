import { defineMove } from '../../moves/define-move.js';

export const KRUT_KNEE_MOVES = {
  // he goes on one knee and gathers himself, open to blows ...
  krutKneel: defineMove({
    name: 'Kneel',
    frames: [46, 1, 1],
    damage: 0,
    hitbox: null,
    calm: true,
    quiet: true,
    armor: true,
    stills: true,
    strip: 'ko',
    then: 'krutLift',
    frameAt: [0, 4, 9, 22, 35],
    frameOrder: [1, 2, 3, 4, 3],
  }),
  // ... and takes wing with one beat, well away from the hero: without it whoever stood over him could
  // strike him down again before he was off the floor, for ever
  krutLift: defineMove({
    name: 'Take Wing',
    frames: [44, 1, 1],
    damage: 0,
    hitbox: null,
    calm: true,
    quiet: true,
    armor: true,
    roams: true,
    strip: 'rise',
    legs: [{ from: 10, until: 44, to: 'apart', rise: 36 }],
    wingBeats: [10, 30],
    frameAt: [0, 10, 18],
  }),
};
