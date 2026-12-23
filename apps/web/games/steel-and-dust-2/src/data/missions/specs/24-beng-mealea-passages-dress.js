// what stands on the floors that are left over the two cellars, whose own floor lies so far under them
const FLOOR_OVER_CELLAR = 48;
const onFloor = (pieces) => pieces.map(([at, name]) => [at, name, FLOOR_OVER_CELLAR]);
// what hangs out of the vault over a floor, a deck or a hollow: the row its roots come out on
const outOfVault = (pieces) => pieces.map(([at, name, row]) => [at, name, 'sky', -row]);

// the stones he came down with, and what the day has grown on them
const HEAP = [
  [54, 'pass-heap', -72],
  [42, 'pass-stones-2', -56],
  [10, 'pass-fern-1'],
  [26, 'pass-leaves-0'],
  [70, 'pass-window', 'behind'],
  [66, 'pass-leaves-1'],
  [93, 'pass-balusters', -1],
  [109, 'pass-fern-0'],
  [120, 'pass-mushrooms-pale'],
];

// a raider slept on the broken cornice, and kept his lamp by the way up
const LEDGE = [
  [166, 'pass-mats', 'top'],
  [160, 'pass-stones-2'],
  [216, 'pass-chips-0'],
  [174, 'pass-puddle-28'],
  [212, 'pass-roots-4', 'hang'],
];

const WATER = [
  [292, 'pass-drum', -2],
  [332, 'frog-off', 'top'],
  [352, 'pass-chips-0', -2],
  [348, 'snail', 'top'],
  [394, 'pass-fern-1'],
];

const HALL = [
  // a dozen of them under the vault, beside the gap where the day falls in
  [388, 'pass-bats', 76],
  ...onFloor([
    [492, 'pass-arcade'],
    [414, 'pass-leaves-0'],
    [512, 'pass-puddle-28'],
  ]),
  [418, 'pass-roots-4', 'hang'],
  [512, 'pass-roots-5', 'hang'],
];

const HALL_CELLAR = [
  // under the crate: its own foot lies in the paving
  [484, 'pass-mound', -22],
  [472, 'pass-stones-2'],
  [512, 'pass-puddle-42'],
  [571, 'pass-lamp-cellar', 10],
];

// over it nothing but the fallen roof, and what has come through its joints
const SQUEEZE = [
  // its longest stone came to rest on what is left of the hall's last pillar
  [555, 'pass-stub', 'top'],
  [640, 'pass-slid', 52],
  [664, 'pass-fern-1', 114],
  [652, 'pass-shoring', 'behind', 16],
  [614, 'pass-stones-2'],
];

// the last camp: they took everything but what stands in the niche
const CAMP = [
  ...onFloor([
    [756, 'pass-niche'],
    [737, 'pass-marigolds'],
    [776, 'pass-incense'],
    [714, 'pass-fern-1'],
  ]),
  [718, 'pass-roots-5', 'hang'],
  [788, 'pass-roots-4', 'hang'],
  // the course its terrace stands on, over the bay that has opened there
  [884, 'pass-buried', -63],
];

const STORE = [
  [756, 'pass-store-shore', 'behind'],
  [728, 'pass-store-carvings', 'behind'],
  [758, 'pass-lamp-floor-dark'],
  [838, 'pass-stones-2'],
];

const HOIST = [
  [1124, 'pass-great-root', 'behind'],
  [1148, 'pass-fern-0'],
  [1134, 'pass-winch'],
  [1116, 'pass-fern-1'],
];

// but for those that hang before a lamp's wall (beng-mealea-passages-hung.js)
const VAULT = outOfVault([
  [158, 'pass-roots-3', 48],
  [326, 'pass-roots-3', 56],
  [490, 'pass-roots-1', 32],
  [566, 'spider', 64],
  [722, 'bat-hang', 48],
  [852, 'pass-gap', 0],
]);

export const PASSAGES_DRESS = [
  ...HEAP,
  ...LEDGE,
  ...WATER,
  ...HALL,
  ...HALL_CELLAR,
  ...SQUEEZE,
  ...CAMP,
  ...STORE,
  ...HOIST,
  ...VAULT,
];
