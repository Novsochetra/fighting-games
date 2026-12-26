// the way in stands on the causeway's end, so it is laid with that zone's dressing: offsets from the
// causeway's left wall, past its 1152 and short of the middle of the road between the two
export const POOLS_WAY_IN_DRESS = [
  [1212, 'pool-way-blocks'],
  [1298, 'pool-way-corner', -80],
];

// the road's own stones, painted whole and laid over its tiles from the weir at the way in to the pit:
// set down by its middle, which lies on the emptied pool's bed
const STONE = [[500, 'pool-stone']];

// what grows under the giant's root, and who sits on it
const LANE = [
  [-66, 'pl-fern-wide', 'behind'],
  [-36, 'pool-squirrel', 'top', 5],
];

// the first chapel over the vault, and the elephant whose trunk the water comes down by
const TERRACE = [
  [96, 'pool-vault', -99],
  [171, 'pool-elephant', -59],
];

const FULL_POOL = [
  [280, 'pool-wall-full', 'behind'],
  [338, 'pl-lotus-deep', 'behind'],
  [264, 'pool-lotus-fallen-a'],
  [296, 'pl-jug'],
  [336, 'pool-drum', 'behind'],
  [350, 'pool-bucket', 44],
];

const DRY_POOL = [
  [553, 'pool-wall-dry', 'behind'],
  // clear of the bridge's posts
  [467, 'pool-lion', 29],
];

const DIVIDING_WALL = [[408, 'pool-fig']];

const SECOND_CHAPEL = [[688, 'pool-horse', -57]];

const CENTRAL_POOL = [
  [824, 'pool-wall-deep', 'behind'],
  [760, 'pool-lintel'],
  [834, 'pool-lotus-stone', 'behind'],
  [892, 'pool-lotus-fallen-b', 'behind'],
];

const CAMP = [[978, 'pool-ox', -64]];

export const POOLS_DRESS = [
  ...STONE,
  ...LANE,
  ...TERRACE,
  ...FULL_POOL,
  ...DRY_POOL,
  ...DIVIDING_WALL,
  ...SECOND_CHAPEL,
  ...CENTRAL_POOL,
  ...CAMP,
];

// what rides on the water of the two full pools: nothing green outlived the emptied one
export const POOLS_FLOATS = [
  [322, 'pl-lotus-flat', { sink: 4, bob: 1 }],
  [262, 'pl-pads-flat', { sink: 4, bob: 1 }],
  // by the horse's kerb, clear of both stone lotuses: their worn tops are the way across
  [743, 'pl-lotus-flat', { sink: 4, bob: 1 }],
];
