function runsOf(rows) {
  return rows.flatMap((row, y) =>
    [...row.matchAll(/#+/g)].map(({ index, 0: run }) => [index, y, run.length, 1]),
  );
}

const SMALL = {
  width: 7,
  poses: [
    [
      [0, 0, 1, 1],
      [6, 0, 1, 1],
      [1, 1, 2, 1],
      [4, 1, 2, 1],
      [3, 1, 1, 2],
    ],
    [
      [3, 0, 1, 1],
      [1, 1, 5, 1],
      [0, 2, 1, 1],
      [6, 2, 1, 1],
    ],
  ],
  beat: [0, 1],
};

const UP = [
  '#.........#',
  '##.......##',
  '###.#.#.###',
  '.#########.',
  '..#######..',
  '....###....',
  '.....#.....',
];

const LEVEL = [
  '...........',
  '....#.#....',
  '.#########.',
  '###########',
  '##.#####.##',
  '#...###...#',
  '.....#.....',
];

const DOWN = [
  '...........',
  '....#.#....',
  '...#####...',
  '.#########.',
  '####.#.####',
  '##.......##',
  '#.........#',
];

// near ones, crossing a shaft of light, show a body and filled wings (`look: 'broad'`)
const BROAD = {
  width: 11,
  poses: [UP, LEVEL, DOWN].map(runsOf),
  beat: [0, 1, 2, 1],
};

export const BAT_SHAPES = { small: SMALL, broad: BROAD };
