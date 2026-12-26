import { defineMove } from '../../moves/define-move.js';
import { showing, standing } from './false-naga-shows.js';

// its neck winds back, holds there, shoots out and snaps shut: the blow falls on the tick its teeth meet,
// `teeth` px ahead of it, and it takes its place for that as it winds back (sim/bosses/false-naga-bite.js)
const BITES = 40;
const windsBack = [
  ...showing('idle', [[0, 1]]),
  ...showing('rise', [[3, 5]]),
  ...showing('bite', [[8, 0]]),
];
const standsUp = [...showing('rest', [[53, 4]]), ...showing('rise', [[58, 5]]), standing(63)];
const bite = (spec) =>
  defineMove({
    frames: [BITES, 4, 24],
    damage: 8,
    knockback: [4.4, -2.6],
    // [tick, sound]: the blow is heard before it lands
    sounds: [
      [6, 'falseNagaCoils'],
      [BITES - 2, 'falseNagaSnaps'],
    ],
    snaps: BITES,
    ...spec,
  });

export const FALSE_NAGA_BITES = {
  // `sinks` of a move is how far it lets itself down at its place while it plays
  falseNagaBite: bite({
    name: 'Bite',
    // its jaws are down at a hero's chest as they shut
    sinks: 4,
    hitbox: [34, -26, 20, 20],
    teeth: 66,
    shorter: 'falseNagaPeck',
    // stretched out over the stones its neck and head can be struck too, as [from, until, shape]
    reachesOut: [37, 54, [9, 34, 60, 30]],
    shows: [
      ...windsBack,
      ...showing('bite', [
        [35, 1],
        [37, 2],
        [39, 3],
        [49, 5],
      ]),
      ...standsUp,
    ],
  }),
  // from over him down on a hero who stands too close to stretch out at
  falseNagaPeck: bite({
    name: 'Peck',
    sinks: 0,
    hitbox: [18, -26, 18, 24],
    teeth: 43,
    reachesOut: [39, 52, [9, 38, 44, 38]],
    shows: [
      ...windsBack,
      ...showing('bolts', [[35, 4]]),
      ...showing('rest', [
        [39, 1],
        [48, 5],
      ]),
      ...standsUp,
    ],
  }),
};
