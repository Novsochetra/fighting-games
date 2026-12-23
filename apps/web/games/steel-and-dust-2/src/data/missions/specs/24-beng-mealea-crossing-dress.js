import { roostAt } from './24-beng-mealea-crossing-roost.js';
import { colsFrom } from './24-beng-mealea-grid.js';

const col = colsFrom(8);

// the lake's bed lies this far under the row its water meets the raft on (lakes.js), and a piece is
// raised from the ground under it: `down` is how many rows nearer the viewer than that row it lies
const BED = 120;
const afloat = (pieces) =>
  pieces.map(([column, name, down = 0]) => [col(column), `crossing-${name}`, BED - down]);

// lotus and reeds grow in islands with clear water between them, off the raft's own way
const GROWING = afloat([
  [-9.6, 'reeds-1', 0],
  [-8.2, 'lotus-1', 2],
  [-6, 'lotus-3', 4],
  [1.6, 'lotus-2', 1],
  [4.3, 'reeds-0', 2],
  [20.9, 'lotus-3', 4],
  [25.2, 'reeds-1', 1],
]);

// one of the causeway's own nagas, gone down where the raft goes by: the largest thing on open water
const DROWNED = afloat([[-0.8, 'naga', -1]]);

// the fishers' lift net and their catch hung out over their stage, and the marker the raiders fly by theirs
const STANDING = [
  [col(8.5), 'crossing-lift-net', BED - 1],
  [col(7.8), 'crossing-catch', BED + 41],
  [col(42.1), 'crossing-streamer', BED - 2],
];

const ALIVE = [
  [col(12), 'crossing-terrapin', 'top'],
  // the buffalo behind the column, clear water before her muzzle, and the one bird on her back
  [col(16), 'crossing-buffalo', BED - 1],
  [col(16.7), 'crossing-egret-rider', BED + 10],
  [col(40.6), 'crossing-kingfisher', BED + 57],
  [col(3), 'fish-ring', BED - 8],
  [col(33.9), 'fish-ring', BED - 10],
];

// the slinger's watch out here: his mats and his water, and what grew there before him
const WATCH = [
  [col(27.5), 'moat-grass-0', 'top'],
  [col(30.1), 'moat-mats', 'top'],
  [col(32.4), 'moat-gourd', 'top'],
];

// the landing: what the raiders have carried over, and on the quay the offerings at the gate's foot
const LANDING = [
  [col(44.6), 'moat-coil'],
  [col(46.7), 'moat-leaves-0'],
  [col(48.4), 'moat-leaves-1'],
  [col(49.3), 'moat-grass-0'],
  [col(50.4), 'moat-fern-1'],
  [col(53.5), 'moat-stones-1'],
  [col(52.6), 'moat-lamp-pole', 'behind'],
  [col(54.6), 'moat-fern-0'],
  [col(55.1), 'moat-mushrooms-0'],
  [col(55.6), 'moat-marigolds'],
  [col(56.4), 'moat-incense', 'behind'],
  [col(56.9), 'moat-grass-1'],
];

// on the last low stone before the old road
const ROOST = roostAt(col(22.6), BED + 15);

export const CROSSING_DRESS = [
  ...DROWNED,
  ...GROWING,
  ...STANDING,
  ...ROOST,
  ...ALIVE,
  ...WATCH,
  ...LANDING,
];
