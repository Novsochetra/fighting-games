import { hideIn } from '../ambushes.js';
import { LEAF_TELL, cover } from './17-koh-ker-tells.js';
import { groundOf, withNoses } from './17-koh-ker-ground.js';

const hide = (kinds, at) => hideIn(kinds, { cover: at, tell: LEAF_TELL });

// out of the rest house into the trees in the green-gold morning: the cart road, a walked rise
// onto a bank held by a forest giant's roots, a dry gully under the fallen giant with a hollow and
// its shrine under the bank, the platform of a ruined brick sanctuary and the looters' yard, then
// steps down to the moat's bank (build spec 1). A raider hides behind the ox-cart, the collapsed
// shrine and the supply stack; the termite mound hides nobody
export const JUNGLE_ROAD = withNoses(
  {
    label: 'Jungle Road',
    scene: 'road',
    screens: 2.5,
    tiles: 'kk-road',
    // a hump over the giant's roots, walked up and down
    ground: groundOf(`
      -300 0  96 0  96 8  112 8  112 16  120 16  120 24  168 24  168 16  176 16
      176 8  272 8  272 16  288 16  288 24  304 24  304 32  320 32  320 40  336 40
      336 48  416 48  416 0  512 0  512 16  528 16  528 32  544 32  544 48  736 48
      736 64  864 64  864 56  880 56  880 48  896 48  896 40  912 40  912 32  928 32
      928 24  944 24  944 16  1260 16
    `),
    platforms: [
      // the bank's overhang over the hollow, the fallen giant across the gully, a root ledge over
      // the bank and a lintel across two stumps on the ruin's platform
      { at: 416, width: 32, top: 48, kind: 'tile', depth: 16 },
      { at: 432, width: 112, top: 48, kind: 'kkTrunk' },
      { at: 360, width: 32, top: 72, kind: 'tile', depth: 16 },
      { at: 648, width: 64, top: 80, kind: 'kkLintel' },
    ],
    backs: [[416, 448, 32, 0]],
    covers: [cover(224, 'cart'), cover(132, 'mound'), cover(600, 'shrine'), cover(792, 'bricks')],
    dress: [
      // parakeets in the leaves over each cover, bursting out up and to the left at a leap
      ...[132, 224, 600, 792].flatMap((at) => [
        [at + 4, 'parakeet', 64],
        [at + 14, 'parakeet', 72],
        [at + 22, 'parakeet', 60],
      ]),
      // what lies buried in the big earth fill of the yard and the ruin, three a screen
      [380, 'rd-inset-roots-a', -30],
      [600, 'rd-inset-boulder', -44],
      [660, 'rd-inset-block', -60],
      [700, 'rd-inset-burrow', -34],
      [770, 'rd-inset-roots-b', -40],
      [840, 'rd-inset-burrow', -62],
      [900, 'rd-inset-block', -50],
      [930, 'rd-inset-roots-a', -28],
      // the road out of the rest house, before the zone's first screen
      [-210, 'rd-grass'],
      [-178, 'rd-pebbles'],
      [-140, 'rd-fern'],
      [-96, 'rd-mushrooms'],
      [-70, 'rd-stump'],
      [-46, 'rd-orchid'],
      [-20, 'rd-drygrass'],
      [20, 'rd-post'],
      [44, 'rd-grass'],
      [70, 'rd-pebbles'],
      [104, 'rd-fern'],
      [120, 'spirit-house', 'behind'],
      [112, 'rd-candles'],
      [140, 'rd-offering'],
      [176, 'rd-drygrass'],
      [200, 'oxen', 'behind'],
      [262, 'rd-wheel'],
      [250, 'rd-leaves'],
      [300, 'rd-mushrooms'],
      [372, 'giant-tree', 'behind'],
      [344, 'rd-orchid'],
      [366, 'rd-grass', 'top'],
      [372, 'rd-anthill'],
      [400, 'rd-drygrass'],
      [420, 'rd-candles'],
      [436, 'rd-lamp'],
      // the gully's shaded earth back across its open part, roots down its left side
      [480, 'gully-back', 'behind'],
      [508, 'gully-back-end', 16],
      [486, 'rd-funguslog'],
      [478, 'rd-pebbles'],
      [496, 'rd-fern'],
      [636, 'rd-bricks'],
      [692, 'brick-stump', 'behind'],
      [632, 'rd-finial'],
      [690, 'rd-leaves'],
      [668, 'rd-grass', 'top'],
      [676, 'rd-pot'],
      [734, 'rd-stump'],
      [744, 'lean-to', 'behind'],
      [742, 'rd-cookfire'],
      [840, 'rd-rope'],
      [850, 'rd-post'],
      [876, 'rd-grass'],
      [906, 'rd-mushrooms'],
      [934, 'rd-drygrass'],
    ],
    breakables: [
      [76, 'jar'],
      [404, 'crate'],
      [664, 'jar', 'top'],
      [856, 'crate'],
    ],
    lights: [
      // the earth fill's two lowest rows in shade
      {
        kind: 'wash',
        color: 'shade',
        from: 360,
        to: 1260,
        topRise: -8,
        bottomRise: -32,
        alpha: 0.25,
        blend: 'multiply',
      },
      // the hollow under the bank: cool shade with the lamp's amber pool
      { kind: 'wash', color: 'shade', from: 416, to: 448, topRise: 32, bottomRise: 0, alpha: 0.22 },
      { kind: 'glow', piece: 'pool-amber', at: 436, rise: 2 },
      { kind: 'glow', piece: 'halo-amber', at: 436, rise: 7 },
      // the gully under the fallen trunk in teal shade
      { kind: 'wash', color: 'shade', from: 448, to: 512, topRise: 40, bottomRise: 0, alpha: 0.15 },
      // soft dapples where the shafts land on the walk line, and one on the cart's tilt top
      ...[
        [72, 0, 'a'],
        [242, 8, 'b'],
        [572, 48, 'a'],
        [652, 48, 'b'],
        [812, 64, 'a'],
        [224, 40, 'c'],
      ].map(([at, rise, cut]) => ({ kind: 'glow', piece: `dapple-${cut}`, at, rise })),
    ],
    waves: [
      { ...hide(['assassin', 'knife', 'grunt'], 224), at: 150, from: 'right' },
      { ...hide(['assassin', 'scrapper', 'knife', 'sling'], 600), at: 620 },
      { ...hide(['assassin', 'shield', 'knife', 'roller'], 792), at: 780 },
    ],
  },
  'rd',
);
