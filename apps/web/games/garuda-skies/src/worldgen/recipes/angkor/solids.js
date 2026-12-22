// How far apart the round solids of a long building stand, close enough to leave no way through.
const STEP = 8;

const FOUR = [
  [1, 1],
  [-1, 1],
  [-1, -1],
  [1, -1],
];

// All in the space of the model. spots: x, z, radius, height. rows: the same from one x, z to
// another. rings: half width x, half width z, radius, height.
const SHAPES = {
  prang: { spots: [[0, 0, 0.34, 1]] },
  prangSmall: { spots: [[0, 0, 0.36, 1]] },
  faceTower: { spots: [[0, 0, 0.4, 1]] },
  ruin: { spots: [[0, 0, 0.42, 0.95]] },
  fig: { spots: [[0, 0, 26, 56]] },
  naga: { spots: [[-2, 0, 8, 10]] },
  greatGallery: {
    rings: [[204, 186, 14, 33]],
    spots: [
      ...FOUR.map(([signX, signZ]) => [signX * 204, signZ * 186, 24, 42]),
      ...[-46, 0, 46].flatMap((aside) => [
        [204, aside, 28, 47],
        [-204, aside, 28, 47],
      ]),
      [0, 186, 28, 47],
      [0, -186, 28, 47],
    ],
  },
  greatCourt: {
    rows: [
      ...[-26, 0, 26].map((deep) => [-204, deep, -134, deep, 9, 26]),
      ...[-182, -160].map((x) => [x, -30, x, 30, 9, 26]),
      ...[-128, 128].map((deep) => [-188, deep, -148, deep, 13, 31]),
    ],
  },
  greatHeart: {
    rings: [
      [126, 112, 14, 44],
      [74, 74, 14, 62],
      [62, 62, 13, 78],
      [50, 50, 12, 91],
    ],
    rows: [
      [-50, 0, 50, 0, 12, 91],
      [0, -50, 0, 50, 12, 91],
    ],
    spots: [
      [126, 0, 24, 54],
      [-126, 0, 24, 54],
      [0, 112, 24, 54],
      [0, -112, 24, 54],
    ],
  },
  westGate: {
    rows: [[0, -112, 0, 112, 14, 32]],
    spots: [-108, -52, 0, 52, 108].map((deep) => [0, deep, 22, 34]),
  },
  gateHouse: {
    rows: [[0, -14, 0, 14, 13, 24]],
    spots: [[0, 0, 22, 29]],
  },
  facesBase: {
    rings: [
      [90, 78, 13, 23],
      [34, 34, 14, 30],
    ],
    spots: [
      [90, 0, 18, 31],
      [-90, 0, 18, 31],
      [0, 78, 18, 31],
      [0, -78, 18, 31],
    ],
  },
  trioBase: {
    rows: [
      [-4, 0, 30, 0, 9, 21],
      [26, 32, 46, 32, 9, 18],
      [26, -32, 46, -32, 9, 18],
    ],
  },
  pyramid: {
    rings: [
      [46, 46, 12, 20],
      [32, 32, 12, 34],
    ],
  },
  pyramidHigh: {
    rings: [
      [50, 50, 12, 28],
      [38, 38, 12, 46],
      [24, 24, 12, 66],
    ],
  },
};

function alongRow([fromX, fromZ, uptoX, uptoZ, radius, tall]) {
  const count = Math.ceil(Math.hypot(uptoX - fromX, uptoZ - fromZ) / STEP);

  return Array.from({ length: count + 1 }, (_, i) => {
    const share = i / count;

    return [fromX + (uptoX - fromX) * share, fromZ + (uptoZ - fromZ) * share, radius, tall];
  });
}

const alongRing = ([halfX, halfZ, radius, tall]) =>
  FOUR.flatMap(([signX, signZ], i) => {
    const [nextX, nextZ] = FOUR[(i + 1) % FOUR.length];

    return alongRow([signX * halfX, signZ * halfZ, nextX * halfX, nextZ * halfZ, radius, tall]);
  });

const partsOf = ({ spots = [], rows = [], rings = [] }) => [
  ...spots,
  ...rows.flatMap(alongRow),
  ...rings.flatMap(alongRing),
];

const PARTS = new Map(Object.entries(SHAPES).map(([model, shape]) => [model, partsOf(shape)]));

export function withSolids(prop) {
  const { model, x, y, z, turn = 0, size = 1 } = prop;
  const parts = PARTS.get(model);
  if (!parts) {
    return prop;
  }

  const across = Math.cos(turn) * size;
  const aslant = Math.sin(turn) * size;
  const solids = parts.map(([left, far, radius, tall]) => ({
    x: x + left * across + far * aslant,
    z: z - left * aslant + far * across,
    y,
    radius: radius * size,
    tall: tall * size,
  }));

  return { ...prop, solids };
}
