// the dead tree the egrets roost in, on its stone in the water, under the place where the great tower
// comes up over the shore: they go up out of it one after the other as the raft comes on

// its own picture (bm_scene_crossing_steps.py): how tall, and the column its foot stands on
const TALL = 68;
const FOOT = 10;
const WIDTH = 50;

// [column, row] of the picture a bird stands on, which way it looks, how it leaves
const PERCHES = [
  [4, 23, 'left', 'second'],
  [30, 18, 'right', 'last'],
];

// `stands` is how far the foot of it is raised
export function roostAt(offset, stands) {
  const left = offset - FOOT;
  const birds = PERCHES.map(([column, row, looks, leaves]) => [
    left + column,
    `crossing-roost-${looks}-${leaves}`,
    stands + TALL - row,
  ]);

  return [[left + WIDTH / 2, 'crossing-roost', stands], ...birds];
}
