import { FALSE_NAGA_SWIMS } from '../../data/enemies/moves/false-naga-swims.js';
import { rises, showing } from '../../data/enemies/moves/false-naga-shows.js';
import { shownAt } from './false-naga-timeline.js';

// each plate that bursts throws it over to the other side, and never long the same way
// (false-naga-breaks.js)
const JOLTS = [
  [0, 'hurt', 0],
  [4, 'hurt', 1],
  [8, 'end', 0],
  [12, 'end', 1],
  [17, 'end', 0],
  [26, 'hurt', 0],
  [30, 'end', 0],
  [34, 'end', 1],
  [40, 'end', 0],
  [46, 'hurt', 0],
  [51, 'end', 1],
  [56, 'end', 0],
];
// it tries to stand up once more, and then its head hangs
const DARKENS = showing('end', [
  [0, 1],
  [10, 0],
  [18, 1],
  [28, 2],
]);
// it rears up a last time, falls over the kerb, and lies a little flatter
const FALLS = showing('end', [
  [0, 3],
  [14, 4],
  [22, 5],
]);
const LIES = ['end', 5];
// as it lies it goes down with its coil, its neck is dragged back after it, and its head slides under last
const SLIDES = showing('end', [
  [0, 5],
  [32, 6],
  [47, 7],
]);

const FRAMES = {
  // struck out of the air it finishes its arc
  falseNagaStops: ({ pool, moveTime }) =>
    pool?.leap ? shownAt(FALSE_NAGA_SWIMS.poolLeap.shows, moveTime) : ['hurt', 0],

  falseNagaComesUp: ({ yielding }) => shownAt(rises(0), yielding.time),
  falseNagaJolts: ({ yielding }) => shownAt(JOLTS, yielding.time),
  falseNagaDarkens: ({ yielding }) => shownAt(DARKENS, yielding.time),
  falseNagaFalls: ({ yielding }) => shownAt(FALLS, yielding.time),
  falseNagaSlides: ({ yielding }) => shownAt(SLIDES, yielding.time),
};

// a click for each of its lights that goes out as it darkens; from `end` 3 on they are painted dark
export const LIGHTS_OUT = [4, 14, 24, 34];

export const falseNagaEndFrame = (boss) => FRAMES[boss.yielding.phase]?.(boss) ?? LIES;
