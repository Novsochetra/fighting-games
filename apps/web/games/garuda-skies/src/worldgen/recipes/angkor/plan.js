// The map of the kingdom, in metres (x east, z north) on a tile of 12288. Everything that has a
// straight edge sits on multiples of 6, the land's cell, so stone banks come out as straight lines.
export const GREAT = { x: 6240, z: 6144 };

// outer: half width of the moat's far bank. inner: half width of the island inside it.
// ways: sides where a causeway crosses the moat. skirt: metres over which the land climbs to it.
export const SITES = [
  {
    kind: 'great',
    x: 6144,
    z: 6144,
    ground: 8,
    outer: [750, 648],
    inner: [582, 480],
    ways: ['west', 'east'],
    skirt: 130,
  },
  {
    kind: 'faces',
    x: 6000,
    z: 8160,
    ground: 9,
    outer: [306, 294],
    inner: [240, 228],
    ways: ['west', 'east', 'north', 'south'],
  },
  { kind: 'pyramid', x: 4980, z: 7500, ground: 88, outer: [84, 84], inner: [84, 84], skirt: 270 },
  {
    kind: 'pyramid',
    x: 8430,
    z: 6660,
    ground: 9,
    outer: [198, 180],
    inner: [144, 126],
    ways: ['south', 'north'],
  },
  {
    kind: 'pyramidHigh',
    x: 10680,
    z: 3000,
    ground: 10,
    outer: [240, 210],
    inner: [174, 144],
    ways: ['west', 'east'],
  },
  {
    kind: 'faces',
    x: 2520,
    z: 2880,
    ground: 9,
    outer: [288, 276],
    inner: [228, 216],
    ways: ['east', 'west'],
  },
  {
    kind: 'jungle',
    x: 7740,
    z: 7740,
    ground: 9,
    outer: [210, 180],
    inner: [162, 132],
    ways: ['west', 'east'],
  },
  {
    kind: 'trio',
    x: 8760,
    z: 4500,
    ground: 9,
    outer: [150, 138],
    inner: [102, 90],
    ways: ['east', 'west'],
  },
  {
    kind: 'trio',
    x: 1020,
    z: 9000,
    ground: 9,
    outer: [150, 138],
    inner: [102, 90],
    ways: ['east', 'west'],
  },
  { kind: 'ruin', x: 5100, z: 4800, ground: 9, outer: [84, 72], inner: [48, 48], ways: ['north'] },
  { kind: 'ruin', x: 7500, z: 3900, ground: 9, outer: [84, 78], inner: [48, 42], ways: ['north'] },
  { kind: 'ruin', x: 10860, z: 7440, ground: 9, outer: [90, 78], inner: [48, 42], ways: ['south'] },
  { kind: 'ruin', x: 3360, z: 9240, ground: 9, outer: [84, 84], inner: [48, 48], ways: ['south'] },
  {
    kind: 'lake',
    x: 8520,
    z: 9000,
    ground: 7,
    outer: [900, 252],
    inner: [66, 60],
    dike: 7,
  },
  {
    kind: 'lake',
    x: 2100,
    z: 7650,
    ground: 7,
    outer: [900, 264],
    inner: [66, 60],
    dike: 7,
  },
];

// Where the forest gave way to rice: x, z, reach and how surely.
export const FARMS = [
  [3500, 5350, 820, 1],
  [3500, 6750, 520, 0.8],
  [2300, 4300, 1100, 1],
  [4420, 5650, 420, 0.7],
  [7700, 5350, 760, 1],
  [9000, 5500, 700, 0.9],
  [8300, 3300, 900, 1],
  [6000, 3300, 1100, 1],
  [11300, 5300, 900, 1],
  [9000, 1700, 1300, 1],
  [4700, 1900, 1200, 1],
  [11500, 8400, 800, 0.9],
  [1100, 5300, 900, 0.9],
  [7300, 9100, 480, 0.7],
  [4400, 8600, 560, 0.7],
  [600, 1000, 900, 0.8],
].map(([x, deep, reach, sure]) => ({ x, z: deep, reach, sure }));

export const VILLAGES = [
  [4150, 6040],
  [3250, 6250],
  [2650, 4700],
  [7250, 5500],
  [8900, 5950],
  [9000, 3500],
  [6200, 3700],
  [11300, 5950],
  [11050, 8000],
  [4600, 2400],
  [8900, 2100],
  [1300, 6000],
  [6250, 9000],
].map(([x, deep]) => ({ x, z: deep }));

// Where a stream leaps off the range: the middle of its wall.
export const FALLS = [
  { x: 2400, z: 9960 },
  { x: 6960, z: 10260 },
  { x: 11700, z: 10560 },
];
