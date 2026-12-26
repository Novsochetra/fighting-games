import { defineMove } from '../../moves/define-move.js';
import { FALSE_NAGA_BITES } from './false-naga-bites.js';
import { FALSE_NAGA_KERB } from './false-naga-kerb.js';
import { OVERLOAD } from './false-naga-overload.js';
import { showing, standing } from './false-naga-shows.js';
import { FALSE_NAGA_SWIMS } from './false-naga-swims.js';

// its hood signals: all of its blades burn, then every other one, as [tick, frame of `call`]
const SIGNALS = [
  [0, 1],
  [17, 2],
  [24, 1],
  [31, 2],
  [38, 1],
];
const signalling = (start) =>
  showing(
    'call',
    SIGNALS.map(([at, frame]) => [start + at, frame]),
  );

// it bows, and its hood snaps open and calls its drones
const calling = (spec) =>
  defineMove({
    frames: [44, 56, 20],
    damage: 0,
    hitbox: null,
    calm: true,
    // a hero who stands beside it swinging does not keep its drones from coming
    armor: true,
    sinks: 0,
    sounds: [[10, 'falseNagaSignals']],
    turnsAt: 1,
    shows: [
      ...showing('call', [[0, 0]]),
      ...signalling(10),
      ...signalling(49),
      ...showing('idle', [
        [98, 2],
        [110, 0],
      ]),
    ],
    ...spec,
  });

// what it does at the kerb; how it goes from pool to pool is in false-naga-swims.js
export const FALSE_NAGA_MOVES = {
  ...FALSE_NAGA_BITES,
  hotShots: defineMove({
    name: 'Hot Shots',
    frames: [48, 36, 16],
    damage: 0,
    hitbox: null,
    armor: true,
    sinks: 9,
    sounds: [[7, 'falseNagaHeats']],
    bolts: { marksAt: 14, at: 48, every: 16, count: 3 },
    shows: [
      ...showing('idle', [[0, 2]]),
      ...showing('bolts', [
        [7, 0],
        [30, 1],
        [34, 2],
        [46, 3],
        [48, 4],
        [55, 1],
        [58, 2],
        [62, 3],
        [64, 4],
        [71, 1],
        [74, 2],
        [78, 3],
        [80, 4],
      ]),
      ...showing('idle', [[91, 1]]),
      standing(97),
    ],
  }),
  droneCall: calling({ name: 'Drones', drones: { at: 10, ends: 'far' } }),
  // a string of drones from each end: its hood calls the second once the first is in the water
  droneCalls: calling({
    name: 'Drones',
    frames: [44, 126, 20],
    drones: { at: 10, ends: 'both' },
    sounds: [
      [10, 'falseNagaSignals'],
      [146, 'falseNagaSignals'],
    ],
    shows: [
      ...showing('call', [[0, 0]]),
      ...signalling(10),
      ...showing('idle', [
        [60, 2],
        [84, 0],
        [108, 1],
        [132, 0],
      ]),
      ...showing('call', [[138, 0]]),
      ...signalling(146),
      standing(186),
    ],
  }),
  ...FALSE_NAGA_KERB,
  ...FALSE_NAGA_SWIMS,
  overload: OVERLOAD,
};
