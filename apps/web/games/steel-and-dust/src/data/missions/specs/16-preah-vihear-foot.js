import { tufts } from './16-preah-vihear-life.js';

// the forest path at the cliff's foot in the amber afternoon: an easy fight on the path, a bank of
// earth and boulders to climb, the raiders' depot under rock shelves with slingers on them, and
// the dock where their rope basket waits under the cliff (build spec 1). Two and a half screens,
// so the basket at the dock stands on the last of them
export const CLIFF_FOOT = {
  label: 'Cliff Foot',
  scene: 'foot',
  screens: 2.5,
  tiles: 'pv-foot',
  ground: [
    [144, 0],
    [144, 8],
    [160, 8],
    [160, 16],
    [272, 16],
    [272, 32],
    [336, 32],
    [336, 48],
    [384, 48],
    [384, 16],
    [640, 16],
    [640, 24],
    [960, 24],
  ],
  // rock shelves over the slab and the depot
  platforms: [
    { at: 352, width: 64, rise: 24, kind: 'tile', depth: 16 },
    { at: 448, width: 48, rise: 32, kind: 'tile', depth: 16 },
    { at: 544, width: 64, rise: 48, kind: 'tile', depth: 16 },
  ],
  dress: [
    // the boulders each rock shelf balances on (behind the fighters)
    [376, 'stem-slab', 'behind'],
    [472, 'stem-depot', 'behind'],
    [576, 'stem-stack', 'behind'],
    [300, 'hawk-high', 'sky'],
    ...tufts('grass-still', [40, 140, 236, 332, 430, 528, 626, 700]),
    [-230, 'trailhead'],
    [20, 'foot-5'],
    [60, 'termite'],
    [96, 'foot-7'],
    [110, 'foot-3'],
    [150, 'foot-0'],
    [196, 'boulders-pair'],
    [228, 'foot-4'],
    [250, 'foot-5'],
    [284, 'foot-6'],
    // the slab's flat top is the +48 run its two steps climb to
    [360, 'slab', -38],
    [392, 'foot-0'],
    [430, 'supply'],
    [470, 'foot-7'],
    [500, 'foot-4'],
    [520, 'cart'],
    [600, 'cold-fire'],
    [616, 'cache'],
    [720, 'dock'],
    // the cliff itself, the ride's first picture, its ragged left edge behind the dock
    [704, 'cliff-wall', 'behind'],
    [790, 'signal-post'],
    [812, 'gong'],
  ],
  breakables: [
    [200, 'jar'],
    [384, 'basket', 'top'],
    [470, 'crate'],
    [472, 'sack', 'top'],
    [560, 'sack'],
    [576, 'jar', 'top'],
    [700, 'crate'],
  ],
  waves: [
    { kinds: ['knife', 'sling', 'grunt', 'jackal'], at: 110 },
    { kinds: ['assassin', 'knife', 'assassin'], at: 420 },
    { kinds: ['shield', 'roller', 'sling', 'macaque'], at: 545 },
  ],
  exit: { kind: 'lift', at: 816, width: 96, ride: 480, ease: [40, 60], arriveAt: 8, art: 'basket' },
};
