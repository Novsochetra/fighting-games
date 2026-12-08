import { hideIn } from '../ambushes.js';
import { LEAF_TELL, cover } from './17-koh-ker-tells.js';
import { groundOf, withNoses } from './17-koh-ker-ground.js';
import { band, inWall, piers } from './17-koh-ker-walls.js';

const hide = (kinds, at) => hideIn(kinds, { cover: at, tell: LEAF_TELL });

// the masonry of the walls that stand in the moat: kerb bands, piers, drain arches and moss
const WALLS = [
  ...band('moat-string', [896, 1104], 32),
  ...band('moat-string', [1120, 1344], 34),
  ...band('moat-string', [1120, 1344], 68),
  ...piers('moat-buttress', 48, [148, 236, 324, 404, 444, 652, 792]),
  ...piers('moat-buttress', 64, [936, 1044]),
  ...piers('moat-buttress', 96, [1130, 1228, 1322]),
  ...inWall('moat-drain', [
    [716, 48],
    [1076, 76],
    [1178, 92],
  ]),
  ...inWall('moat-moss-a', [
    [190, 30],
    [990, 50],
    [1300, 80],
  ]),
  ...inWall('moat-moss-b', [
    [290, 40],
    [1270, 44],
  ]),
];

// the moat in bright late morning, the whole pyramid across the water: the bank with its looted
// pedestals, the broken causeway, its spans broken over the water (a pier to hop, a bamboo bridge
// low on the water), the islet of toppled sanctuaries, the Red Gate's platform with the raiders'
// palisade in its passage, and the inner court where their treadwheel hoist waits (build spec 2)
export const THE_MOAT = withNoses(
  {
    label: 'The Moat',
    scene: 'moat',
    screens: 3.5,
    tiles: 'kk-moat',
    // the causeway walked over a broken parapet, down into a sunken span and over a second
    // parapet; the islet in two levels, the lone doorway on the upper
    ground: groundOf(`
    -300 16  112 16  112 24  128 24  128 32  176 32  176 40  192 40  192 48  224 48
    224 40  240 40  240 32  288 32  288 24  304 24  304 16  336 16  336 24  352 24
    352 32  400 32  400 40  416 40  416 48  448 48  448 40  464 40  464 32  576 32
    576 0  608 0  608 16  624 16  624 32  700 32  700 40  716 40  716 48  790 48
    790 40  806 40  806 32  880 32  880 40  896 40  896 48  1104 48  1104 56
    1120 56  1120 64  1344 64
  `),
    moats: [
      [352, 384, 'pool'],
      [464, 480, 'pool'],
      [496, 520, 'pool'],
      [552, 576, 'pool'],
      [832, 864, 'pool'],
    ],
    platforms: [
      // the bamboo bridge low on the water, a second pier on the shore, a lintel across two stumps
      // and a slab on the leaning doorway's top
      { at: 488, width: 88, top: 0, kind: 'kkBambooLow' },
      { at: 584, width: 32, top: 32, kind: 'tile', depth: 32 },
      { at: 272, width: 64, top: 64, kind: 'kkLintel' },
      { at: 728, width: 48, top: 104, kind: 'tile', depth: 16 },
    ],
    fences: [1092],
    // the causeway, the islet and the gate's platform stand in the moat; the shore between is dry
    shallows: [
      [128, 576],
      [608, 1104],
    ],
    covers: [
      cover(232, 'lintel'),
      cover(600, 'blocksB'),
      cover(716, 'blocks'),
      cover(1160, 'cart'),
    ],
    dress: [
      ...WALLS,
      // the bank's own earth over its face, the causeway's masonry ending against it in a stepped
      // cap, reeds where the water starts
      [-86, 'moat-bank', -64],
      [42, 'moat-bank', -64],
      [104, 'moat-stepcap'],
      [120, 'mt-reeds'],
      [138, 'mt-arum'],
      // ripple rings at the piers' feet and under the lotus, foam under the spout, dragonflies
      ...[368, 472, 504, 560, 846].map((at) => [at, 'mt-ripple', 148]),
      [858, 'mt-foam', 148],
      ...[380, 470, 510, 560, 840].map((at, i) => [at, 'dragonfly', 154 + (i % 3) * 4]),
      [24, 'feet-pedestal', 'behind'],
      [64, 'mt-mooring'],
      [84, 'feet-pedestal', 'behind'],
      [50, 'mt-reeds'],
      [104, 'mt-kerbstone'],
      [150, 'mt-colonette'],
      [176, 'mt-candles'],
      [210, 'mt-fishpot'],
      [300, 'mt-bricks'],
      [336, 'mt-kerbstone'],
      [392, 'mt-spears'],
      [430, 'mt-stone'],
      [448, 'mt-driftwood'],
      [486, 'mt-lantern'],
      [540, 'mt-frog', 'top'],
      // lotus riding the water in the gaps (a raise of 148 over a gap's bed is the water's line), the
      // egret on the shore and the monitor lizard on the causeway
      [504, 'mt-lotus', 148],
      [562, 'mt-lotus', 148],
      [846, 'mt-lotus', 148],
      [630, 'mt-egret'],
      [330, 'mt-monitor'],
      [582, 'mt-reeds'],
      [596, 'mt-arum'],
      [650, 'drum-roped'],
      [752, 'doorway', 'behind'],
      [730, 'mt-drum'],
      [760, 'mt-garland-a'],
      [790, 'mt-column'],
      [812, 'mt-incense'],
      [742, 'fig-basin', 'behind'],
      [866, 'spout', -22],
      [910, 'mt-fragment'],
      // the pyramid's first wall and the hoist's towers, as the hoist's ride starts with them
      [1114, 'court-shaft', -8],
      [1094, 'court-shaft-corner', 0],
      [1078, 'court-tower-left', 0],
      [1196, 'court-tower-right', -16],
      [1076, 'shaft-tower-foot', 0],
      [1194, 'shaft-tower-foot', 0],
      [1000, 'red-gate', 'behind'],
      [1076, 'mt-bricks'],
      [1126, 'sort-table', 'behind'],
      [1150, 'mt-basin'],
      [1196, 'drum-stack', 'behind'],
      [1216, 'mt-garland-b'],
      [1232, 'mt-lantern'],
      [1226, 'treadwheel', 'behind'],
      [1292, 'hoist-foot', 'behind'],
    ],
    breakables: [
      [160, 'jar'],
      [296, 'basket', 'top'],
      [660, 'jar'],
      [800, 'basket'],
      [1070, 'jar'],
      [1210, 'basket'],
    ],
    waves: [
      { ...hide(['assassin', 'knife', 'sling', 'scrapper'], 232), at: 230 },
      { ...hide(['assassin', 'scrapper', 'knife', 'jackal'], 716), at: 730 },
      { kinds: ['shield', 'sling', 'knife', 'roller'], at: 990 },
      { ...hide(['assassin', 'shield', 'juggernaut', 'knife'], 1160), at: 1190 },
    ],
    exit: {
      kind: 'lift',
      at: 1248,
      width: 96,
      ride: 420,
      ease: [40, 60],
      arriveAt: 8,
      art: 'hoist',
    },
  },
  'moat',
);
