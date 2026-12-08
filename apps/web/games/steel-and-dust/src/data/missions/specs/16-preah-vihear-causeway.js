import { overAir } from './16-preah-vihear-air.js';
import { tufts } from './16-preah-vihear-life.js';

// the naga balustrade behind the fighters, post to post (29 px a stretch) from one offset to another
const RAIL = 29;
// under the road: a pier every 96 px from the screen's foot to 16 below the kerb, and a drain arch
// in every second bay between them (skipping the span's open air); [offset, the road's rise there],
// so each pier ends at the screen's foot and no further
const PIERS = [
  [40, 48],
  [136, 32],
  [232, 32],
  [424, 48],
  [520, 48],
  [616, 72],
  [712, 64],
  [808, 56],
  [904, 56],
  [1000, 56],
  [1096, 72],
  [1192, 72],
  [1288, 72],
];
const UNDER_ROAD = [
  ...PIERS.map(([offset, rise]) => [offset, `cause-pier-${rise + 16}`, -(rise + 32)]),
  ...PIERS.filter((_, i) => i % 2 === 0).map(([offset]) => [offset + 48, 'cause-drain', -64]),
];

const nagaRail = (from, to) =>
  Array.from({ length: Math.floor((to - from) / RAIL) }, (_, i) => [from + i * RAIL, 'naga-rail']);

// the wind: a long raised road between naga balustrades, a broken span over open sky, the road
// heaved into two treads, a quiet shrine, the raiders' kite camp, and the foot of their scaffold
// against the great wall of the top terrace (build spec 4). Three and a half screens, so the lift
// at the scaffold's foot stands on the last of them
export const NAGA_CAUSEWAY = {
  label: 'Naga Causeway',
  scene: 'causeway',
  screens: 3.5,
  tiles: 'pv-cause',
  ground: [
    [-300, 48],
    [64, 48],
    [64, 40],
    [80, 40],
    [80, 32],
    [256, 32],
    [256, 40],
    [272, 40],
    [272, 48],
    [360, 48],
    [360, 16],
    [392, 16],
    [392, 48],
    [560, 48],
    [560, 64],
    [592, 64],
    [592, 72],
    [704, 72],
    [704, 64],
    [720, 64],
    [720, 56],
    [1040, 56],
    [1040, 64],
    [1056, 64],
    [1056, 72],
    [1344, 72],
  ],
  moats: [
    [336, 360, 'air'],
    [392, 416, 'air'],
  ],
  platforms: [
    // the two halves of the broken span's bridge, a raiders' lookout trestle and the deck hung
    // over the kite camp
    { at: 328, width: 32, rise: 0, kind: 'pvBridgeLeft' },
    { at: 400, width: 32, rise: overAir(48), kind: 'pvBridgeRight' },
    { at: 144, width: 64, rise: 32, kind: 'pvTrestle' },
    { at: 880, width: 64, rise: 16, kind: 'pvHangDeck' },
  ],
  dress: [
    ...UNDER_ROAD,
    ...nagaRail(24, 316),
    ...tufts('grass-wind', [30, 222, 300, 440, 620, 1152]),
    [44, 'cloth'],
    [1080, 'cloth'],
    [320, 'naga-stub'],
    [424, 'naga-stub'],
    ...nagaRail(436, 612),
    ...nagaRail(724, 1124),
    [14, 'naga-end-left'],
    [1136, 'naga-end-right'],
    [120, 'kite-high', 'sky'],
    [430, 'kite-wide', 'sky'],
    [700, 'kite-small', 'sky'],
    [936, 'kite-wide', 'sky'],
    [60, 'brazier-bowl'],
    [212, 'wreck-cart'],
    [500, 'wreck-crane'],
    [640, 'shrine'],
    [662, 'altar'],
    [690, 'causeway-frangipani'],
    [800, 'tent'],
    [866, 'kite-rack'],
    [952, 'gallows'],
    [990, 'kite-winch'],
    [1040, 'fire-ring'],
    [1100, 'scaffold-wall'],
    [1186, 'scaffold-frame-left'],
    [1310, 'scaffold-frame-right'],
    [1180, 'scaffold-foot'],
    [1306, 'signal-post'],
  ],
  breakables: [
    [130, 'crate'],
    [420, 'sack'],
    [600, 'jar'],
    [740, 'crate'],
    [900, 'sack', 'top'],
    [1120, 'crate'],
  ],
  waves: [
    { kinds: ['scrapper', 'sling', 'vulture', 'jackal'], at: 150 },
    { kinds: ['scrapper', 'knife', 'sling'], at: 470 },
    { kinds: ['assassin', 'assassin', 'knife', 'assassin'], at: 760 },
    { kinds: ['shield', 'juggernaut', 'sling', 'roller'], at: 929 },
  ],
  // gusts toward the edge; the wind-breaks, the wrecked cart and the trestle's legs are cover
  wind: {
    strength: 0.35,
    period: 540,
    gust: 110,
    warn: 70,
    cover: [
      [96, 136],
      [144, 208],
      [208, 248],
      [800, 840],
      [1010, 1050],
    ],
  },
  exit: {
    kind: 'lift',
    at: 1200,
    width: 96,
    ride: 390,
    ease: [30, 50],
    arriveAt: 8,
    art: 'scaffold',
    opening: 'ride',
  },
};
