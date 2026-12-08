import { hideIn } from '../ambushes.js';
import { LEAF_TELL, cover } from './17-koh-ker-tells.js';
import { groundOf, withNoses } from './17-koh-ker-ground.js';
import { BROKEN } from './17-koh-ker-walls.js';
import {
  TIERS_CONTACTS,
  TIERS_DUST,
  TIERS_LIGHTS,
  TIERS_SHADES,
} from './17-koh-ker-tiers-light.js';
import { TIERS_WALLS as WALLS } from './17-koh-ker-tiers-walls.js';

const hide = (kinds, at) => hideIn(kinds, { cover: at, tell: LEAF_TELL });

// the pyramid's first terraces at hard white midday, level with the treetops: off the hoist onto
// the terrace, the torn tier the looters dug into (scaffold decks over it, their tunnel under it),
// the higher terrace, the great stair's landing with its offering and the crane yard where the
// derrick holds a looted pedestal on its hook (build spec 4)
export const LOWER_TIERS = withNoses(
  {
    label: 'Lower Tiers',
    scene: 'tiers',
    screens: 3,
    tiles: 'kk-tier',
    // the half tier on the first terrace, walked up and down
    // the looters' pit dug into the higher terrace
    // a slumped stretch before the landing, walked down and up
    // a block fallen in the crane yard, a step up to its decks
    ground: groundOf(`
      -300 16  144 16  144 24  160 24  160 32  224 32  224 24  240 24  240 16
      352 16  352 8  368 8  368 0  512 0  512 16  528 16  528 32  544 32  544 48
      560 48  560 64  640 64  640 48  656 48  656 32  688 32  688 48  704 48  704 64
      720 64  720 56  736 56  736 48  800 48  800 56  816 56  816 64  832 64  832 80
      896 80  896 64  1040 64  1040 80  1056 80  1056 64  1152 64
    `),
    platforms: [
      { at: 296, width: 48, top: 48, kind: 'kkScaffold' },
      { at: 368, width: 48, top: 32, kind: 'kkScaffold' },
      { at: 416, width: 32, top: 48, kind: 'kkScaffoldTall' },
      // the tunnel's roof: one slab with broken ends and teeth under it
      { at: 448, width: 80, top: 64, kind: 'kkRoofSlab' },
      // the crane yard's decks, a route over it
      { at: 904, width: 48, top: 96, kind: 'kkScaffold' },
      { at: 956, width: 32, top: 112, kind: 'kkScaffoldTall' },
      { at: 992, width: 48, top: 96, kind: 'kkScaffold' },
      { at: 664, width: 32, top: 88, kind: 'kkHang2' },
    ],
    // the stair's first tread laid as a whole block down to the tunnel floor, not a lone tread
    // with the tunnel's dark under it
    blocks: [[512, 528, 16, 0]],
    // the pyramid's next wall behind the terraces, the red core the looters dug into, and their
    // tunnel's wall under the paving
    backs: [
      [100, 230, 64, 16, null, BROKEN],
      [300, 352, 64, 16, null, BROKEN],
      [352, 448, 64, -8, 'back-core'],
      [448, 560, 64, -8, 'back-tunnel'],
      [640, 704, 64, 32, 'back-tunnel'],
    ],
    covers: [cover(250, 'blocks'), cover(474, 'stack'), cover(936, 'stack'), cover(1030, 'crate')],
    dress: [
      // the pyramid's next wall that the pedestal's ride climbs, as the ride starts with it
      [922, 'tier-shaft', 0],
      [902, 'tier-shaft-corner', 0],
      ...TIERS_CONTACTS,
      ...WALLS,
      [-20, 'hoist-head', 'behind'],
      [120, 'tr-grass-wind'],
      [140, 'tr-rope'],
      [170, 'tr-lichen'],
      [196, 'tr-sapling'],
      [300, 'scaffold-tower', 'behind'],
      [280, 'tr-chips'],
      [330, 'tr-prybar'],
      [400, 'shoring', 'behind'],
      [376, 'tr-broom'],
      [424, 'tr-lantern'],
      [500, 'tr-crate'],
      // the stair out of the tunnel, one piece over the ground's steps, its foot on the tunnel floor
      [544, 'tier-stair', -48],
      [470, 'tr-gourd'],
      // grass hanging from the lip of the higher terrace's riser behind the first terrace
      [150, 'tr-hangtuft', 36],
      [230, 'tr-hangtuft', 36],
      [310, 'tr-hangtuft', 36],
      [420, 'tr-hangtuft', 'hang'],
      [460, 'tr-hangtuft', 'hang'],
      [580, 'tr-fern'],
      [606, 'tr-mallet'],
      [660, 'tripod-crane', 'behind'],
      [700, 'tr-weed'],
      [730, 'fig-blocks', 'behind'],
      [760, 'tr-nest'],
      [790, 'tr-chisels'],
      [812, 'tr-leaves'],
      [814, 'grand-stair', 'behind'],
      // the candles and the offering on the great stair's first tread, where nobody stands
      [846, 'rd-candles', 16],
      [862, 'rd-offering', 16],
      [874, 'mt-incense', 16],
      [874, 'incense', 28],
      // the back wall's sockets, and its geckos
      [130, 'tier-socket-a', 30],
      [268, 'tier-socket-b', 22],
      [330, 'tier-socket-a', 38],
      [200, 'tier-figroots-a', 48],
      [620, 'gecko', 40],
      [930, 'gecko', 56],
      // the looters' pit: a dark arch dug into its back, their lantern and a sack of loot
      [664, 'tier-drain'],
      [684, 'tr-lantern'],
      [878, 'mt-garland-a'],
      [906, 'tr-poles'],
      [960, 'tarp-shelter', 'behind'],
      [984, 'ob-drums'],
      [1020, 'block-stack', 'behind'],
      [1040, 'tr-sawhorse'],
      [1060, 'derrick', 'behind'],
      [1136, 'tr-tuft-wind'],
      ...TIERS_SHADES,
      ...TIERS_DUST,
    ],
    // blocks the looters pried loose drop from the lip above the first terrace
    fallingBlocks: [
      { at: 150, trigger: 110 },
      { at: 290, trigger: 250 },
    ],
    breakables: [
      [130, 'crate'],
      [392, 'sack'],
      [620, 'crate'],
      [672, 'sack'],
      [920, 'crate'],
      [1044, 'sack'],
    ],
    lights: TIERS_LIGHTS,
    waves: [
      { ...hide(['assassin', 'knife', 'sling', 'roller'], 250), at: 220 },
      { ...hide(['assassin'], 474), at: 430 },
      { kinds: ['scrapper', 'shield', 'knife', 'macaque'], at: 700 },
      { ...hide(['assassin', 'shield', 'sling', 'juggernaut'], 936), at: 990 },
    ],
    exit: {
      kind: 'lift',
      at: 1056,
      width: 88,
      ride: 420,
      ease: [40, 60],
      arriveAt: 8,
      art: 'pedestal',
    },
  },
  'tier',
  [[512, 576]],
);
