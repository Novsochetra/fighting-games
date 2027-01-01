import { dropIn } from '../ambushes.js';
import { COURTS_DRESS } from './28-banteay-srei-dawn-courts-dress.js';
import { COURTS_EXIT } from './28-banteay-srei-dawn-exits.js';
import { gridOf } from './28-banteay-srei-dawn-grid.js';

const { at, floors } = gridOf(0);

const LANDING = 40;
const WALL = 88;
const COURT = 24;
const PIT = -16;
const TERRACE = 56;
const LONG_STAGE = 53;
const HIGH_STAGE = 120;
// past a whole number of screens, so its stone ends on the world's grid as it began
const WIDTH = 1512;
const SCREEN = 384;

const GROUND = [
  // the hoist's landing in the Moat goes on level to the foot of the wall it climbs
  [-1, WALL],
  // off the temple's wall and down its breach into the first court
  [14, 72],
  [15, 56],
  [16, 40],
  [18, COURT],
  // the first low gate's step
  [27, 32],
  // the raiders' pit, and the hole they dug on under the library
  [36, PIT],
  [56, 0],
  [57, 16],
  [58, 32],
  [59, 40],
  // the second court
  [65, 32],
  [66, COURT],
  // the second gate, and the last court
  [73, 32],
  [82, COURT],
];

const shown = (from, width, top) => ({
  at: from,
  width,
  top,
  kind: 'tile',
  bare: true,
  roof: true,
});

export const OLD_COURTS = {
  label: 'The Courts',
  scene: 'court',
  screens: WIDTH / SCREEN,
  tiles: 'sd-court',
  ambience: { wind: 0.12 },
  ground: floors({ from: LANDING, to: WIDTH }, GROUND),
  // the hole's floor lies in the shade of the terrace over it
  lights: [
    {
      kind: 'shade',
      color: 'sdCourt',
      from: at(38),
      to: at(53),
      topRise: PIT + 4,
      bottomRise: -32,
      alphas: [0.35],
      ends: [8, 8],
      brow: 0,
    },
  ],
  platforms: [
    // the library's terrace and its broken end, laid stone over the hole
    { at: at(38), width: 208, top: TERRACE, kind: 'tile', depth: 24, roof: true, tread: true },
    { at: at(51), width: 32, top: TERRACE - 8, kind: 'tile', depth: 16, roof: true, tread: true },
    shown(107, 96, HIGH_STAGE),
    shown(259, 176, LONG_STAGE),
  ],
  breakables: [],
  crate: 672,
  waves: [
    // a slinger keeps watch on the raiders' own stage
    { kinds: ['knife', 'grunt'], from: 'right', at: at(6), standing: [['sling', 140, HIGH_STAGE]] },
    { kinds: ['shield', 'knife', 'assassin'], at: at(24), standing: [['hodman', 390, LONG_STAGE]] },
    // two at work in the hole they dug under the library
    {
      kinds: ['sawyer', 'grunt'],
      at: at(43),
      standing: [
        ['grunt', 690, PIT],
        ['bomber', 780, PIT],
      ],
    },
    { ...dropIn(['assassin', 'knife', 'grunt']), at: at(66) },
    { kinds: ['shield', 'sawyer', 'sling', 'grunt'], at: at(80) },
  ],
  dress: COURTS_DRESS,
  exit: COURTS_EXIT,
};
