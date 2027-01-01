import { HALL_EXIT } from './28-banteay-srei-dawn-exits.js';
import { HALL_DRESS } from './28-banteay-srei-dawn-hall-dress.js';
import { gridOf } from './28-banteay-srei-dawn-grid.js';

const { at, floors } = gridOf(12);

const COURT = 24;
const LANDING = 40;
const POOL = -24;
// no deeper than a man wades
const WATER = -12;
const BRIDGE = 56;
// its far end has sunk a little: a hero on the raft can jump to it
const SUNK = 50;
const TANK = 56;
const BASIN = 48;
const TUNNEL = 24;
const PLATFORM = 80;
// past a whole number of screens, so its stone ends on the world's grid as it began
const WIDTH = 1212;
const SCREEN = 384;

const GROUND = [
  // the Courts' ground goes on level to where it ends
  [-1, LANDING],
  // under the hole: down over fallen stones to the low water
  [11, 24],
  [12, 8],
  [14, POOL],
  // the stair of fallen blocks up to the pump
  [52, -8],
  [53, 8],
  [54, 24],
  [56, LANDING],
  [57, 56],
  [58, 72],
  [59, PLATFORM],
];

// the old tank the machine stands in, its floor lower in the middle; the drain runs through under it
const tank = (block, blocks, top) => ({
  at: at(block),
  width: blocks * 16,
  top,
  depth: top - TUNNEL,
  kind: 'tile',
  roof: true,
  tread: true,
});

const shown = (from, width, top) => ({
  at: from,
  width,
  top,
  kind: 'tile',
  bare: true,
  roof: true,
});

export const OLD_HALL = {
  label: 'Under the Courts',
  scene: 'hall',
  screens: WIDTH / SCREEN,
  tiles: 'sd-hall',
  ambience: { wind: 0.04, water: 0.3 },
  ground: floors({ from: COURT, to: WIDTH }, GROUND),
  flood: {
    still: true,
    basins: [[at(14), at(52), WATER, { look: 'hall', over: true, falls: false, open: true }]],
    floats: [
      [270, 'hall-leaves-wide', { sink: 4 }],
      [512, 'hall-leaves-small', { sink: 4 }],
      [772, 'hall-leaves-small', { sink: 4 }],
    ],
  },
  platforms: [
    // the old bridge its pictures show, broken in the middle
    shown(196, 240, BRIDGE),
    shown(478, 80, SUNK),
    { at: 424, width: 74, top: WATER + 6, kind: 'sdHallRaft74', floats: 6 },
    tank(34, 4, TANK),
    tank(38, 6, BASIN),
    tank(44, 5, TANK),
  ],
  breakables: [],
  crate: 612,
  waves: [
    { kinds: ['knife', 'grunt', 'assassin'], from: 'right', at: at(8) },
    // one keeps watch on the old bridge
    {
      kinds: ['shield', 'grunt', 'knife'],
      from: 'right',
      at: at(24),
      standing: [['sling', 380, BRIDGE]],
    },
    // two of them guard the machine, the others come round under it
    {
      kinds: ['sawyer', 'grunt', 'knife'],
      at: at(41),
      standing: [
        ['hodman', 640, BASIN],
        ['bomber', 770, TANK],
      ],
    },
    { kinds: ['shield', 'sawyer', 'sling', 'grunt'], at: at(66) },
  ],
  dress: HALL_DRESS,
  exit: HALL_EXIT,
};
