// the test map of the kit sheets: terraces, stairs of 8, a cave with a back wall and a pillar, two
// hollows with ragged undersides, slabs with stones under them, thin ledges
const [CELL, ROAD] = [16, 184];
export const WIDTH = 72 * CELL;

// [first column, rise], each up to the next one
const GROUND = [
  ...[
    [-4, 0],
    [5, 8],
    [6, 16],
    [7, 24],
    [8, 32],
    [9, 48],
    [18, -16],
    [30, 0],
    [31, 16],
  ],
  ...[
    [32, 32],
    [38, 24],
    [39, 16],
    [40, 8],
    [41, 24],
    [47, 48],
    [56, 72],
    [62, 40],
    [68, 16],
  ],
];
// [first column, past the last, underside's rise]
const HOLLOWS = [
  [14, 18, 24],
  [41, 47, 0],
  [59, 62, 40],
];
// [first column, past the last, top, underside]: a slab with stones under it, a pillar, ledges
const MASSES = [
  ...[
    [17, 31, 64, 40],
    [19, 22, 40, 24],
    [25, 26, 40, -16],
    [27, 30, 40, 32],
  ],
  ...[
    [21, 27, 112, 96],
    [22, 25, 96, 88],
    [34, 37, 80, 72],
    [38, 39, 72, 56],
    [2, 5, 56, 40],
  ],
  ...[
    [49, 54, 104, 80],
    [50, 52, 80, 72],
    [65, 69, 88, 80],
    [11, 13, 96, 80],
  ],
];
const BACKS = [
  [18, 30, 60, -16],
  [59, 62, 44, 0],
];
export const FIGHTERS = [
  ['hero', 1.5, 0],
  ['raider', 3.6, 0],
  ['hodman', 11.5, 48],
  ['hero', 20.5, -16],
  ['raider', 23.3, -16],
  ['hodman', 28, -16],
  ['hero', 19, 64],
  ['raider', 28.5, 64],
  ['hero', 34, 32],
  ['hero', 44, 24],
  ['raider', 50, 48],
  ['hodman', 52.6, 48],
  ['hero', 58, 72],
  ['raider', 64, 40],
  ['hero', 70, 16],
];

export function terrainOf() {
  const heights = new Int16Array(WIDTH + 200).fill(ROAD - 16);
  GROUND.forEach(([from, rise], i) => {
    const to = GROUND[i + 1]?.[0] ?? 90;
    heights.fill(ROAD - rise, Math.max(0, from * CELL), Math.min(heights.length, to * CELL));
  });

  return { heights, platforms: [], water: [] };
}

const spanOf = ([from, to, top, bottom]) => ({
  ...{ from: from * CELL, to: to * CELL, top: ROAD - top, bottom: ROAD - bottom },
});

export const masses = MASSES.map(spanOf);
export const backs = BACKS.map(spanOf);
export const hollows = HOLLOWS.map(([from, to, rise]) => ({
  ...{ from: from * CELL, to: to * CELL, bottom: ROAD - rise, floor: ROAD + 56 },
}));

// past this column the ground is the neighbour's
export const materials = [{ from: 52 * CELL, to: 90 * CELL }];

// where a fighter's feet are, in the picture's own pixels (two to a world pixel)
export const feetOf = ([, column, rise]) => [column * CELL * 2, (ROAD - rise) * 2];
