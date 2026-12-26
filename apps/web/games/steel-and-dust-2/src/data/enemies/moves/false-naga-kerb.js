import { defineMove } from '../../moves/define-move.js';
import { showing, standing } from './false-naga-shows.js';

// the box round its neck and head as they lie on the stones, all of it open to blows
const LIES = [9, 38, 60, 38];

// a rest is `leant`: its neck lies on the stones (sim/bosses/false-naga-lean.js draws it), and what
// strikes it then counts double and is written large
const rest = (ticks, spec) =>
  defineMove({
    frames: [6, ticks, 10],
    damage: 0,
    hitbox: null,
    quiet: true,
    calm: true,
    exposed: true,
    leant: true,
    sinks: 0,
    blowsOff: true,
    reachesOut: [6, 6 + ticks, LIES],
    shows: showing('rest', [[0, 0]]),
    ...spec,
  });

// the blow of its tail and the rest that always follows it
export const FALSE_NAGA_KERB = {
  // its tail comes up behind it and stands in a bow over its hood before it falls; `lifts` is how much of
  // the way up from its pool to the stones the blades fall on it has gone, as [tick, hundredths]
  // (sim/bosses/false-naga-seat.js)
  bladeTail: defineMove({
    name: 'Blade Tail',
    frames: [54, 6, 28],
    damage: 10,
    hitbox: [11, -14, 34, 14],
    knockback: [3.2, -4],
    knockdown: true,
    armor: true,
    sinks: 0,
    sounds: [
      [3, 'falseNagaRaises'],
      [49, 'falseNagaWhips'],
    ],
    slaps: 54,
    lifts: [
      [0, 0],
      [8, 0],
      [44, 100],
    ],
    // its tail comes up through the pool on this tick
    breaksOut: 7,
    // the bow is held, and falls in two ticks; its blades stay driven into the stones while the wave
    // leaves them, and its tail goes back over it the way it came
    shows: [
      ...showing('idle', [[0, 1]]),
      ...showing('slap', [
        [6, 0],
        [11, 1],
        [17, 2],
        [22, 3],
        [52, 4],
        [69, 3],
        [74, 2],
        [79, 1],
        [82, 0],
      ]),
      // the bite's drawing serves for its head on its way down to the stones
      ...showing('bite', [[85, 4]]),
    ],
    then: 'overheats',
    keepsFacing: true,
  }),
  overheats: rest(110, { name: 'Overheated', answers: 'ventsBlow' }),
  // struck down at rest it lifts its head, all its vents blow at once, and the steam throws the hero back
  ventsBlow: defineMove({
    name: 'The Vents Blow',
    frames: [34, 6, 18],
    damage: 5,
    hitbox: [-34, -30, 82, 34],
    knockback: [4.6, -3],
    knockAway: true,
    armor: true,
    quiet: true,
    sinks: 0,
    sounds: [
      [2, 'falseNagaPressure'],
      [33, 'falseNagaVentsBlow'],
    ],
    throwsBack: 33,
    shows: [
      ...showing('rest', [
        [0, 3],
        [3, 5],
        [8, 4],
      ]),
      ...showing('call', [
        [20, 0],
        [32, 1],
      ]),
      ...showing('rise', [[48, 5]]),
      standing(53),
    ],
  }),
  burntOut: rest(150, { name: 'Burnt Out' }),
};
