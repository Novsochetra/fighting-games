import { defineMove } from '../../moves/define-move.js';
import { beating } from './krut-timing.js';

const REST = [0, 1, 2, 3];

// on a high perch he is stone to every blow, and none of the hero's lights find him; only his own
// feather, struck back, brings him down (krut-feather-back.js). On his way there he is out of reach
const high = (length) => ({
  damage: 0,
  hitbox: null,
  quiet: true,
  calm: true,
  roams: true,
  onHighPerch: true,
  noShadow: true,
  asStone: [0, length + 1],
});

export const KRUT_PERCH_MOVES = {
  krutPerch: defineMove({
    name: 'Perch',
    frames: [40, 1, 1],
    ...high(42),
    noShadow: false,
    asStone: [16, 43],
    vanish: [16, 43],
    legs: [{ from: 0, until: 40, to: 'high', rise: 44 }],
    flaps: true,
    wingBeats: [2, 24],
    then: 'krutPerched',
  }),
  krutPerched: defineMove({
    name: 'Perch',
    frames: [50, 1, 1],
    ...high(52),
    strip: 'perch',
    onStone: true,
    lands: 'soft',
    then: 'krutPerchThrow',
    ...beating(REST, 13, 52),
  }),
  krutPerchThrow: defineMove({
    name: 'Feather Blades',
    frames: [44, 4, 22],
    ...high(70),
    calm: false,
    strip: 'attack',
    onStone: true,
    wingLightAt: 24,
    feathersAt: 44,
    then: 'krutPerchRest',
    frameAt: [0, 14, 30, 44, 49, 60],
  }),
  // his feathers stand on the floor below him now: time to send one back
  krutPerchRest: defineMove({
    name: 'Perch',
    frames: [150, 1, 1],
    ...high(152),
    strip: 'perch',
    onStone: true,
    ...beating(REST, 13, 152),
  }),
  // the low one a jumping blow reaches
  krutLowPerch: defineMove({
    name: 'Perch',
    frames: [36, 1, 1],
    damage: 0,
    hitbox: null,
    calm: true,
    quiet: true,
    roams: true,
    legs: [{ from: 0, until: 36, to: 'low', rise: 32 }],
    flaps: true,
    wingBeats: [2, 22],
    then: 'krutLowRest',
  }),
  krutLowRest: defineMove({
    name: 'Perch',
    frames: [130, 1, 1],
    damage: 0,
    hitbox: null,
    calm: true,
    quiet: true,
    roams: true,
    noShadow: true,
    strip: 'perch',
    onStone: true,
    lands: 'soft',
    ...beating(REST, 13, 132),
  }),
};
