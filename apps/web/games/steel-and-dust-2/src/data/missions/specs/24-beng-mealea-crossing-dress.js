import { perchesOf } from './24-beng-mealea-crossing-roost.js';
import { colsFrom } from './24-beng-mealea-grid.js';

const col = colsFrom(8);

// the lake's bed lies this far under the row its water meets the raft on (lakes.js), and a piece is
// raised from the ground under it: `down` is how many rows nearer the viewer than that row it lies
const BED = 120;
const afloat = (pieces) =>
  pieces.map(([column, name, down = 0]) => [col(column), `crossing-${name}`, BED - down]);

// lotus and reeds grow in islands with clear water between them, off the raft's own way
const GROWING = afloat([
  [-9.2, 'lotus-1', 2],
  [2.2, 'reeds-0', 1],
  [4, 'lotus-2', 3],
  [20.9, 'lotus-3', 4],
  [25, 'reeds-1', 1],
]);

// one of the causeway's own nagas, gone down where the raft goes by: the largest thing on open water
const DROWNED = afloat([[-1.4, 'naga', -1]]);

const ALIVE = [
  [col(12), 'crossing-terrapin', 'top'],
  // the buffalo between the last pillar and the sunken slab, and the one bird on her back
  [col(37.2), 'crossing-buffalo', BED - 1],
  [col(37.6), 'crossing-egret-rider', BED + 21],
  [col(41.6), 'crossing-kingfisher', BED + 45],
  [col(9.6), 'fish-ring', BED - 8],
  [col(33.9), 'fish-ring', BED - 10],
];

// the slinger's watch out here: his mats and his water
const WATCH = [
  [col(30.1), 'crossing-mats', 'top'],
  [col(32.4), 'crossing-gourd', 'top'],
];

// the quay: what the raiders have carried over, and the offerings at the gate's foot
const LANDING = [
  [col(59.2), 'crossing-coil'],
  [col(51.6), 'crossing-grass'],
  [col(53.6), 'crossing-offering'],
  [col(61.4), 'crossing-leaves'],
  [col(63.4), 'crossing-fern'],
];

export const CROSSING_DRESS = [
  ...DROWNED,
  ...GROWING,
  ...perchesOf(col(23)),
  ...ALIVE,
  ...WATCH,
  ...LANDING,
];
