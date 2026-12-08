import { hideIn } from '../ambushes.js';
import { LEAF_TELL, cover } from './17-koh-ker-tells.js';
import { groundOf, withNoses } from './17-koh-ker-ground.js';
import { BROKEN, band, inWall, piers } from './17-koh-ker-walls.js';

const hide = (kinds, at) => hideIn(kinds, { cover: at, tell: LEAF_TELL });

// the bleached walls of the terraces: kerb bands, piers, niches and cracks
const WALLS = [
  ...band('top-string', [96, 304], 24),
  ...band('top-string', [448, 736], 24),
  ...band('top-string', [896, 1152], 24),
  ...band('top-string', [896, 1152], 56),
  ...piers('top-buttress', 48, [180, 280, 470, 580, 700]),
  ...piers('top-buttress', 80, [960, 1060]),
  ...inWall('top-niche', [[520, 40]]),
  // screens 3 and 4: blocks fallen out, lichen down the courses, a swift's nest in a dark niche
  ...inWall('top-niche-nest', [[1010, 40]]),
  ...inWall('top-socket', [
    [640, 30],
    [860, 36],
    [1090, 48],
  ]),
  ...inWall('top-lichen-a', [
    [940, 30],
    [1120, 30],
  ]),
  ...inWall('top-lichen-b', [
    [700, 40],
    [1050, 56],
  ]),
  ...inWall('wall-crack-b', [[240, 60]]),
  ...inWall('wall-crack-a', [[900, 50]]),
];

// the bare upper tiers above the trees under hard sun against the storm wall, the wind in the
// hero's face: a terrace, the fallen corner over open air (a bamboo bridge to the one pier left,
// blocks hung on chains above it, two broken ledges below), the raiders' iron-tipped mast on the
// next terrace, the last stair into the storm and the sixth tier with the second derrick (build
// spec 6)
export const UPPER_TIERS = withNoses(
  {
    label: 'Upper Tiers',
    scene: 'upper',
    screens: 3,
    tiles: 'kk-top',
    // a slumped stretch, walked down and up
    // a broken parapet the mast stands on
    ground: groundOf(`
      -300 32  104 32  104 24  120 24  120 16  200 16  200 24  216 24  216 32
      304 32  400 32  432 32  448 32  604 32  604 40  620 40  620 48  700 48  700 40
      716 40  716 32  736 32  736 40  752 40  752 48  768 48  768 56  784 56  784 64
      800 64  800 72  816 72  816 80  1152 80
    `),
    // the pedestal arrives over open air at the terrace's broken edge, its top flush with the
    // paving, and stays hanging there to stand on (`kkPedestalRest`: its top, drawn by the ride)
    moats: [
      [-96, 96, 'air'],
      [304, 400, 'air'],
      [432, 448, 'air'],
      // a second small gap on the sixth tier, crossed on a hanging block
      [848, 896, 'air'],
    ],
    platforms: [
      { at: 4, width: 92, top: 32, kind: 'kkPedestalRest' },
      { at: 304, width: 96, top: 32, kind: 'kkBambooHigh' },
      { at: 320, width: 32, top: 0, kind: 'tile', depth: 24 },
      { at: 368, width: 32, top: 16, kind: 'tile', depth: 24 },
      { at: 336, width: 16, top: 56, kind: 'kkHang1' },
      { at: 368, width: 32, top: 72, kind: 'kkHang2' },
      { at: 560, width: 48, top: 64, kind: 'kkScaffold' },
      { at: 856, width: 32, top: 80, kind: 'kkHang2' },
    ],
    // the bleached wall behind the terraces, never behind the fallen corner's open air
    backs: [
      [96, 296, 64, 32, null, BROKEN],
      [456, 736, 64, 32, null, BROKEN],
      // the last terrace's wall gives way to the next tier's, which the last ride climbs
      [816, 902, 112, 80, null, BROKEN],
    ],
    covers: [
      cover(216, 'crate'),
      cover(520, 'blocksB'),
      cover(924, 'windbreak'),
      cover(1016, 'windbreak'),
    ],
    dress: [
      // the wall the last ride climbs, its foot under the walk line, as the ride starts with it
      [922, 'top-shaft', -16],
      [902, 'top-shaft-corner', -16],
      ...WALLS,
      // the paving's torn ends over the open air (a raise over the air's bed)
      [87, 'top-edge', 120],
      [313, 'top-edge-r', 120],
      [857, 'top-edge-r', 168],
      [887, 'top-edge', 168],
      [110, 'tp-tuft-wind'],
      [136, 'tp-slab'],
      [160, 'tarped-pedestal', 'behind'],
      [250, 'tp-chain'],
      [272, 'ob-barrow'],
      [292, 'tp-grass-wind'],
      // the two broken ledges below the fallen corner: grass under them, twigs and a nest on them (a
      // raise over the open air's bed puts a piece on a ledge's top)
      [336, 'tr-hangtuft', 'hang'],
      [384, 'tr-hangtuft', 'hang'],
      [326, 'tp-twigs', 160],
      [376, 'tp-nest', 176],
      [408, 'tp-cairn'],
      [454, 'tp-chunk'],
      [470, 'tp-lichen'],
      [496, 'tp-lantern-lit'],
      [620, 'mast', 'behind'],
      // the last stair, one piece over the ground's six treads, its foot on the tier below
      [784, 'top-stair', -24],
      [640, 'tp-bowl'],
      [668, 'tool-rack', 'behind'],
      [700, 'tp-feather-a'],
      [716, 'tp-grass-wind'],
      [760, 'tp-tuft-wind'],
      [808, 'tp-lump'],
      [846, 'tp-candles'],
      [870, 'tp-crates'],
      [960, 'tp-bell'],
      [990, 'tp-stub'],
      [1000, 'wicker-crate', 'behind'],
      [1030, 'tp-jar'],
      [1060, 'derrick', 'behind'],
      [1140, 'tp-tuft-wind'],
    ],
    breakables: [
      [150, 'basket'],
      [284, 'sack'],
      [480, 'basket'],
      [690, 'sack'],
      [880, 'basket'],
      [1034, 'sack'],
    ],
    waves: [
      { ...hide(['assassin', 'knife', 'scrapper', 'vulture'], 216), at: 190 },
      { ...hide(['assassin', 'shield', 'sling', 'vulture'], 520), at: 590 },
      { ...hide(['assassin', 'juggernaut', 'shield', 'sling'], 924), at: 980 },
    ],
    exit: {
      kind: 'lift',
      at: 1056,
      width: 88,
      ride: 220,
      ease: [30, 40],
      arriveAt: 8,
      art: 'pedestalTop',
    },
  },
  'top',
  [[736, 832]],
);
