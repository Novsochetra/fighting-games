// `[offset, piece, where]` each: every piece is one of data/backdrops/banteay-chhmar-dress-*.js
const SHORE = [
  [-71, 'cz-arch-bank'],
  // the great fig's root over the line where the two roads' stones meet
  [-139, 'cz-fig-root'],
  [-88, 'cw-sedge'],
  [-42, 'cz-serpent-old', 'behind'],
  [-12, 'cw-tuft'],
  [-2, 'cz-lotus-tall'],
  [20, 'cz-lotus-low'],
  [80, 'cz-jar-ladle'],
];

const ROAD = [
  [210.5, 'cz-arches-road'],
  [129, 'cz-serpent', 'behind'],
  [146, 'cz-offering', 'behind'],
  [249, 'cz-serpent-rail', 'behind'],
  [226, 'cw-tuft'],
  [294, 'cz-basket-pegs'],
];

const SPILLWAY = [
  [366, 'cz-moss'],
  [392, 'cz-bridge', 'behind'],
  [410, 'cz-heap-low', 'behind'],
  [472, 'cz-piers', 'behind'],
  [540, 'cz-fern'],
  [588, 'cz-pier-broad', 'behind'],
  [628, 'cz-pier-stump', 'behind'],
  [672, 'cz-fern'],
  [716, 'cw-sedge'],
  [767, 'cz-tree'],
];

const LOADING_PLACE = [
  [936, 'cz-arch-terrace'],
  [848, 'cz-mallet'],
  [884, 'cz-lamp', 9],
  [902, 'cz-tea'],
  [872, 'cz-coil', 'top'],
  [1001, 'cz-crane'],
];

const WATER_STAIR = [
  [1040, 'cw-tuft'],
  [1096, 'cz-lion', 'behind'],
  [1134, 'cz-lantern'],
  [1146, 'cz-mooring-post'],
];

// the quay of the next zone: this one's half of the road shows the other half of it
const QUAY = [[1452 - 116, 'mt-quay']];

export const CAUSEWAY_DRESS = [
  ...SHORE,
  ...ROAD,
  ...SPILLWAY,
  ...LOADING_PLACE,
  ...WATER_STAIR,
  ...QUAY,
];
