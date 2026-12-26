import { air, loops, movers, HIDE_TELL } from './neak-pean-air-kit.js';
import {
  DRAGONFLY,
  drips,
  EGRETS,
  fallingLeaf,
  FOOTINGS,
  FRONT_PLANTS,
  LOW_SUN,
  BOSS_WATER,
  LEAF_SHADE,
  leafRing,
  POOL_WAVES,
  ROBBED_LAKE,
  SANCTUARY_LIGHT,
  TREE_GRIP,
  VAULT_LIGHT,
  WAY_ON,
} from './neak-pean-air-island-life.js';
import { SPRING } from './neak-pean-air-island-spring.js';
import { fish, flock, glitter, spaced } from './neak-pean-air-life.js';
import { TRUNK } from './neak-pean-well-head.js';

// one glint in the open water of each arch, never on its stone
const SPARKS = [
  [58, 171],
  [136, 171],
];

// the low sun comes on the lake's one path of light once the False Naga lies still
const LOW_SPARKS = [
  [230, 146],
  [240, 141],
];

// they come out from behind the sanctuary's tower, each far enough from the others to be whole against
// the blue: among the leaves right of it only crumbs of them would show
const APART = [
  { late: 0, off: 0 },
  { late: 82, off: -8 },
  { late: 176, off: 5 },
];
const EGRETS_FAR = spaced(
  flock([236, 54], [-150, 52], { count: APART.length, every: 1500, start: 60 }),
  APART,
);

// shown only in the dusk of the False Naga's overload, or a hero is lost against the dark trunk
const DUSK_TREE = {
  kind: 'npIsland',
  part: 'duskTree',
  plane: 'back',
  name: 'dress/is-tree-dusk-0',
  x: 0,
  y: 85,
};

const own = air(
  [
    DUSK_TREE,
    { ...loops('back', SANCTUARY_LIGHT), underLight: 'gold' },
    { ...loops('back', ROBBED_LAKE), underLight: 'robbed' },
    loops('back', leafRing),
    movers('back', fallingLeaf, EGRETS_FAR),
    EGRETS,
    ...BOSS_WATER,
    loops('over', LEAF_SHADE, glitter(SPARKS)),
    movers(
      'road',
      fish('fry', [308, 348], 192, { ticks: 310, start: 60 }),
      drips([54, 160], [138, 160], [70, 162]),
    ),
    loops('road', VAULT_LIGHT, POOL_WAVES, TREE_GRIP),
    FOOTINGS,
    DRAGONFLY,
    loops('front', FRONT_PLANTS),
    HIDE_TELL,
  ],
  {
    afterBoss: [
      { ...loops('back', LOW_SUN), underLight: 'gold' },
      SPRING,
      loops('over', WAY_ON, glitter(LOW_SPARKS, { gold: true })),
    ],
  },
);

// the great tree's trunk lies before the raft that brought the hero up (neak-pean-well.js)
export const ISLAND_AIR = { ...own, fx: [...own.fx, TRUNK.name] };
