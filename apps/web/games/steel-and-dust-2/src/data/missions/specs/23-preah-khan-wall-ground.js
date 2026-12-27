import { archOf } from '../hollow-shapes.js';
import { colsFrom, masses } from './22-sambor-prei-kuk-kit.js';

export const col = colsFrom(12);

export const WALL_GROUND = [
  [-19, 72],
  // the landing's worn end: one coping stone still stands, the next two are gone, the last lies in its bed
  [-9, 80],
  [-7, 64],
  [-5, 72],
  // the long stair, its lower half broken by the sledges
  [-4, 64],
  [-3, 56],
  [-2, 48],
  [-1, 40],
  [2, 32],
  [3, 24],
  [4, 0],
  [6, -8],
  // the foot of the great wall, 192 level; then the raiders' heap of pried blocks, a stair of four
  [18, 0],
  [19, 8],
  [20, 16],
  [21, 24],
  // the ground goes on under the scaffold and in through the wall
  [22, -8],
  // the tunnel's fallen roof lies in a heap under its hole
  [33, 0],
  [34, 8],
  [35, 16],
  [37, 8],
  [38, 0],
  [39, -8],
  // the breach: its floor, two shelves of rubble, the far lip
  [46, -16],
  [48, -8],
  [49, 16],
  [51, 40],
  // the walk again: a coping stone the bridge is made fast behind, and the next one gone
  [53, 80],
  [54, 64],
  [55, 72],
  // the gate's gallery roof
  [66, 80],
];

// their undersides are painted (`pk_wall_painted.py`): the kit hangs nothing there
const painted = (hollows) => hollows.map((hollow) => [...hollow, { bare: true }]);

export const WALL_HOLLOWS = [
  // the baray's old sluice, under the landing
  ...painted(archOf(col(-9), col(-4), { spring: 0, crown: 32, floor: -24 })),
  // the way through the gate, under the walk
  ...painted(archOf(col(59), col(65), { spring: 16, crown: 48, floor: -8 })),
  // under the roof that falls: the roof is a picture, and there is no floor
  [col(66), col(71), 80, -56],
  // the shaft's own wall begins in this column, and four pixels of it would stand at the screen's edge
  [col(71), col(72), 216, -56],
];

// the rampart over the tunnel, 24 to 40 thick, open where its roof fell in; the length beside that hole has
// sunk and thins out toward it, or a head on the heap would be in its stones; and a stone of the parapet
// still stands where the bridge begins. Under their coping they are one picture (`wall/painted-rampart`)
const paintedUnder = (blocks) => blocks.map((block) => [...block, { paintedUnder: true }]);

export const WALL_BLOCKS = paintedUnder(
  masses(col, [
    [29, 31, 72, 32],
    [31, 35, 72, 48],
    [37, 38, 64, 48],
    [38, 39, 64, 40],
    [39, 40, 64, 32],
    [40, 44, 72, 48],
    [44, 46, 80, 40],
  ]),
);

export const WALL_BACKS = masses(col, [
  [-9, -4, 40, -24],
  // behind the broken left edge of the gate, or the sky shows through beside its door
  [59, 60, 16, -8],
  [66, 71, -8, -56],
]);
