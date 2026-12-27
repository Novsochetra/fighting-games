// the preview's test map, after the user's terrain reference: steps of 8 and of 16, a deep pit, an
// overhang with a cave and its back wall under it, floating ledges of 2, 3 and 6 cells, a lone block,
// a stair, a bridge over a gap, a crag over a cave
const [CELL, ROAD] = [16, 184];
export const WIDTH = 72 * CELL;

// [first column, rise], each up to the next one
const GROUND = [
  ...[
    [-4, 0],
    [6, 8],
    [8, 16],
    [10, 24],
    [12, 40],
    [15, 56],
  ],
  // a deep pit, then up out of it by a stair
  ...[
    [22, -24],
    [25, -8],
    [26, 8],
    [27, 24],
    [28, 40],
  ],
  // the bank the bridge starts on, the gap under it, the far bank
  ...[
    [34, 72],
    [38, -16],
    [46, 72],
  ],
  // a stair of 8 down, and the crag over its cave
  ...[
    [50, 64],
    [51, 56],
    [52, 48],
    [53, 40],
    [56, 0],
    [60, 80],
    [68, 32],
  ],
];
// [first column, past the last, underside's rise, floor's rise]
const HOLLOWS = [
  [16, 22, 24, -24],
  [62, 68, 48, 0],
];
// [first column, past the last, top, underside]
const MASSES = [
  [2, 4, 56, 40],
  [6, 7, 88, 72],
  [17, 20, 112, 96],
  [24, 30, 96, 80],
  [31, 32, 72, 56],
  [38, 46, 72, 48],
  [41, 43, 48, 32],
  [53, 56, 96, 72],
];
const BACKS = [
  [16, 22, 40, -24],
  [62, 68, 60, 0],
  [39, 45, 56, -16],
];
// [sprite, column, rise]
export const FIGHTERS = [
  ...[
    ['hero', 1.5, 0],
    ['raider', 4.8, 0],
    ['hero', 13.6, 40],
    ['raider', 18, 56],
  ],
  ...[
    ['hero', 19, -24],
    ['hero', 27, 96],
    ['raider', 30, 40],
    ['hero', 36, 72],
  ],
  ...[
    ['raider', 43, 72],
    ['hero', 41, -16],
    ['raider', 54.6, 40],
    ['hero', 64, 80],
    ['hero', 65, 0],
  ],
];

export function terrainOf() {
  const heights = new Int16Array(WIDTH + 200);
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
export const hollows = HOLLOWS.map(([from, to, rise, floor]) => ({
  ...{ from: from * CELL, to: to * CELL, bottom: ROAD - rise, floor: ROAD - floor },
}));

// where a fighter's feet are, in world pixels
export const feetOf = ([, column, rise]) => [column * CELL, ROAD - rise];
