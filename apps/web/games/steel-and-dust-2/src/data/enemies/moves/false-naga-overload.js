import { defineMove } from '../../moves/define-move.js';
import { ENTERS, GOES_DOWN, GONE, comesUp, dives, showing, wakes } from './false-naga-shows.js';
import { SHUT_SOUND } from './false-naga-swims.js';

// the ticks the water stands up on as it overloads, so far apart that one round has run off before the
// next is told, the last a little quicker; and between them the ticks it hangs over to one side on
const BEATS = [127, 197, 267, 331];
const HALF_BEATS = [162, 232, 299];
const OVERLOAD_ENDS = 384;

// it curls up flat, and as the water stands up it rises to its full height; as the water falls it leans
// over to one side and hangs there, and draws itself in for the next
const [FLAT, HALF_UP, UP, BURNS, FRONT, TO_FRONT, UPRIGHT, TO_BACK, BACK] = [
  0, 1, 2, 3, 4, 5, 6, 7, 8,
];
const risesTo = (beat, drawnIn) => [
  [beat - 11, drawnIn],
  [beat - 8, UP],
  [beat - 6, TO_BACK],
  [beat - 4, BACK],
  [beat - 2, BURNS],
];
const leansOver = (beat, [halfWay, there]) => [
  [beat - 16, BACK],
  [beat - 13, UPRIGHT],
  [beat - 8, halfWay],
  [beat - 3, there],
  [beat + 20, halfWay],
];
const OVERLOADS = [
  [104, HALF_UP],
  [108, FLAT],
  ...risesTo(BEATS[0], HALF_UP),
  ...leansOver(HALF_BEATS[0], [TO_FRONT, FRONT]),
  ...risesTo(BEATS[1], HALF_UP),
  ...leansOver(HALF_BEATS[1], [TO_BACK, BACK]),
  ...risesTo(BEATS[2], TO_FRONT),
  ...leansOver(HALF_BEATS[2], [TO_FRONT, FRONT]),
  ...risesTo(BEATS[3], TO_FRONT),
  [351, BACK],
  [354, UPRIGHT],
  [362, UP],
];

// while the water of a round falls and the next has not come up it hangs still, and whoever has stayed
// close to it between the columns strikes it as if it rested
const OPENS = HALF_BEATS.map((beat) => [beat - 8, beat + 22]);
const HEATS = BEATS.slice(1).map((beat) => [beat - 34, 'falseNagaHeats']);

// all it has left goes into the pool at once: it stands up out of the middle to its full height
export const OVERLOAD = defineMove({
  name: 'Overload',
  frames: [BEATS[0], OVERLOAD_ENDS - BEATS[0], 20],
  damage: 0,
  hitbox: null,
  armor: true,
  bossUltimate: true,
  titled: { x: 192, y: 34, scale: 2, plate: 'waterPlate' },
  enters: ENTERS,
  vanish: [14, 97],
  glides: { from: GONE, until: 77, to: 'middle' },
  depth: [...GOES_DOWN, ...comesUp(79)],
  // it lets its coil down behind the stones, so that its full height has room on the screen
  sinks: 12,
  sounds: [SHUT_SOUND, [104, 'falseNagaOverloads'], ...HEATS],
  columns: { beats: BEATS },
  opens: OPENS,
  // its `hurt` drawing serves as a bow
  shows: [
    ...dives(),
    ...wakes(79),
    ...showing('hurt', [[98, 2]]),
    ...showing('call', [[101, 0]]),
    ...showing('over', OVERLOADS),
    ...showing('hurt', [[371, 2]]),
    ...showing('rest', [
      [OVERLOAD_ENDS, 4],
      [OVERLOAD_ENDS + 6, 0],
    ]),
  ],
  then: 'burntOut',
  keepsFacing: true,
});
