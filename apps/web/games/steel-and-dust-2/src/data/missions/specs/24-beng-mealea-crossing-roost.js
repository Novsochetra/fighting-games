// the dead tree the egrets roost in, on its stone in the water (`bmHeldBlock32`): they go up out of it one
// after the other as the raft comes on

// its picture lies with this row on the screen's row 93, and its middle column on the stone's middle
const TOP = 93;
const MIDDLE = 42;
// the lake's bed, from which a piece is raised
const BED = 316;

// [column, row] of the picture a bird stands on, which way it looks, how it leaves
const PERCHES = [
  [13, 21, 'left', 'second'],
  [74, 21, 'right', 'last'],
];

export const perchesOf = (offset) =>
  PERCHES.map(([column, row, looks, leaves]) => [
    offset - MIDDLE + column,
    `crossing-roost-${looks}-${leaves}`,
    BED - TOP - row,
  ]);
