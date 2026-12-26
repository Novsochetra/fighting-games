import { defineMove } from '../../moves/define-move.js';
import {
  ENTERS,
  GOES_DOWN,
  GONE,
  comesUp,
  dives,
  rises,
  showing,
  standing,
} from './false-naga-shows.js';
import { LEAP, leaping } from './false-naga-leaps.js';

// the timelines sim/bosses/false-naga-*.js reads: `depth` is how far under it is, [tick, world pixels],
// after its hood has shut; `enters` when the water closes over it; `glides` when and where the long
// dark shape goes; `swells` when the pool stands up where it will come out

// its hood is heard shutting before the pool closes over it
export const SHUT_SOUND = [1, 'falseNagaShuts'];

const swim = (spec) =>
  defineMove({
    damage: 0,
    hitbox: null,
    quiet: true,
    calm: true,
    enters: ENTERS,
    sounds: [SHUT_SOUND],
    ...spec,
  });

const LEAP_CALL = swim({
  name: 'Once Round',
  frames: [24, 105, 6],
  armor: true,
  vanish: [14, 135],
  glides: { from: GONE, until: 59, to: 'leapEnd' },
  // long as it is it goes round but once, so wide that it is seen on both sides of the pier, and turns
  // back before it comes under the arch of the bank
  circles: { from: 61, until: 127, times: 1, wide: 48, astern: 12 },
  boils: { from: 96, until: 128 },
  swells: { from: 104, until: 134, high: 0.42, over: 'leapEnd' },
  sounds: [SHUT_SOUND, [61, 'falseNagaNears'], [98, 'falseNagaNears']],
  depth: GOES_DOWN,
  shows: dives(),
  then: 'poolLeap',
});
const POOL_LEAP = defineMove({
  name: 'From Pool to Pool',
  frames: [2, LEAP.ends - 6, 4],
  damage: 14,
  // its head, and at the mouth of a pool all that follows it: under the middle of its way there is room to
  // stand
  hitbox: [-18, -22, 36, 18],
  knockback: [3, -3.6],
  knockdown: true,
  armor: true,
  quiet: true,
  calm: true,
  leaps: LEAP,
  shows: leaping(),
  then: 'leapRise',
});

export const FALSE_NAGA_SWIMS = {
  deepGlide: swim({
    name: 'Under the Lake',
    frames: [24, 54, 36],
    armor: true,
    vanish: [14, 88],
    glides: { from: GONE, until: 74, to: 'near' },
    swells: { from: 60, full: 78, until: 90, high: 0.24 },
    depth: [...GOES_DOWN, ...comesUp(76)],
    shows: [...dives(), ...rises(76)],
  }),
  leapCall: LEAP_CALL,
  poolLeap: POOL_LEAP,
  // once it has turned it is no sooner in the far pool than it leaps back
  leapCalls: { ...LEAP_CALL, then: 'leapOut' },
  leapOut: { ...POOL_LEAP, then: 'leapBack' },
  leapBack: swim({
    name: 'Once Round',
    frames: [4, 44, 2],
    armor: true,
    enters: undefined,
    vanish: [0, 50],
    circles: { from: 2, until: 46, times: 1, astern: 12 },
    boils: { from: 14, until: 46 },
    swells: { from: 22, until: 49, high: 0.42, over: 'leapEnd' },
    sounds: [[2, 'falseNagaNears']],
    depth: [[0, 96]],
    shows: dives(),
    then: 'poolLeap',
  }),
  leapRise: swim({
    name: 'Up Again',
    frames: [20, 30, 10],
    enters: undefined,
    vanish: [0, 32],
    glides: { from: 0, until: 18, to: 'close' },
    sounds: [],
    depth: [[0, 96], ...comesUp(20)],
    shows: [...showing('rise', [[0, 0]]), ...rises(20)],
  }),
  slabsGo: swim({
    name: 'The Slabs Go',
    frames: [127, 38, 12],
    armor: true,
    quiet: false,
    vanish: [14, 97],
    glides: { from: GONE, until: 77, to: 'middle' },
    depth: [...GOES_DOWN, ...comesUp(79)],
    sounds: [SHUT_SOUND, [110, 'falseNagaSignals']],
    takesSlabs: 125,
    shows: [
      ...dives(),
      ...rises(79),
      ...showing('call', [
        [111, 0],
        [121, 1],
        [131, 2],
        [141, 1],
        [151, 2],
      ]),
      ...showing('idle', [[161, 1]]),
      standing(169),
    ],
  }),
};
