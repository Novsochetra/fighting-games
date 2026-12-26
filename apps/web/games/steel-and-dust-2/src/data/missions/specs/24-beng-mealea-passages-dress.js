// what stands on the floors that are left over the two cellars, whose own floor lies so far under them
const FLOOR_OVER_CELLAR = 48;
const onFloor = (pieces) => pieces.map(([at, name]) => [at, name, FLOOR_OVER_CELLAR]);

// the end of the roofs' road, which their ride down shows a little of past their own zone (`roofs-road`)
const ROOFS = [-1640, 'roofs-road', -56];
// the painting of the whole zone, from the wall before it on; the ground it is measured from is 200 over the
// road there
const ROAD = [-150, 'pass-road', -200];

const HEAP = [
  [62, 'roofs-rubble-1'],
  [116, 'pass-mushrooms'],
  [168, 'pass-baluster'],
];

const WATER = [[252, 'frog-off', 'top']];

const HALL = [
  // nine of them under what is left of the upper floor
  [518, 'pass-bats', 11],
  [452, 'roofs-rubble-0'],
  [492, 'roofs-fern-0'],
  ...onFloor([[560, 'roofs-rubble-1']]),
];

const SQUEEZE = [[632, 'roofs-rubble-1']];

// the last camp: they took everything but what stands in the niche
const CAMP = onFloor([
  [722, 'pass-offering'],
  [736, 'pass-lamp-bowl'],
  [770, 'pass-lamp-bowl'],
  [787, 'pass-incense'],
]);

const HOIST = [[1168, 'pass-winch']];

export const PASSAGES_DRESS = [
  ROOFS,
  ROAD,
  ...HEAP,
  ...WATER,
  ...HALL,
  ...SQUEEZE,
  ...CAMP,
  ...HOIST,
];
