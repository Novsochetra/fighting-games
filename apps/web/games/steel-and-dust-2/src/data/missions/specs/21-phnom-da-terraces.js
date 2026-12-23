import { hideIn, surfaceIn } from '../ambushes.js';
import { TERRACES_EXIT } from './21-phnom-da-exits.js';
import { gridOf } from './21-phnom-da-grid.js';
import { TERRACES_DRESS } from './21-phnom-da-terraces-dress.js';

const { at, floors } = gridOf(8);

// a wagtail on the heap, its tail never still: up and off the screen before the raider under it leaps
const WAGTAIL_TELL = {
  sprite: 'terrace-wagtail-mate',
  period: 70,
  twitch: 6,
  glintRange: 120,
  burst: 'leaves',
  flush: 'terrace-wagtail-flight',
  flushTicks: 4,
  flushRise: 1.8,
  flees: true,
};

// where the divers of the collapse wait under the water, among the low reeds by the tunnel's ledge
const DIVE_SPOTS = [478, 518];

// a vault is a picture of its own from the walk line down, so the ground's is taken away there
const vaulted = (from, to, rise) => [at(from), at(to), rise];

export const BRICK_TERRACES = {
  label: 'Brick Terraces',
  scene: 'terraces',
  screens: 3,
  tiles: 'pd-terrace',
  ambience: {
    rain: [
      [0, 0.5],
      [900, 0],
    ],
    water: 0.2,
    insects: [
      [500, 0],
      [1000, 0.3],
    ],
    wind: 0.2,
    calls: { bell: 20 },
  },
  ground: floors({ from: 32, to: 1152 }, [
    [10, 40],
    [11, 48],
    [17, 64],
    // heaved up by the frangipani's roots
    [24, 80],
    // a step at the terrace's foot, the way back up out of the collapse
    [26, 16],
    [27, 0],
    [33, 16],
    [34, 32],
    [35, 48],
    // the court has settled before the blind door, and holds the rain
    [38, 40],
    [43, 48],
    [46, 56],
    [47, 64],
    [48, 72],
    [49, 80],
    [52, 64],
    // under the terrace's end, where a vault has fallen in, and the stump of its far pier
    [60, 16],
    [61, 0],
    [63, 32],
    [67, 96],
  ]),
  moats: [
    // where the terrace has washed out beside its first great vault
    [at(15), at(17), 'air'],
    [at(64), at(67), 'air'],
  ],
  hollows: [
    vaulted(0, 9, 32),
    vaulted(10, 11, 40),
    vaulted(11, 15, 48),
    vaulted(17, 24, 64),
    vaulted(24, 25, 80),
    vaulted(36, 38, 48),
    vaulted(38, 43, 40),
    vaulted(43, 45, 48),
    vaulted(46, 47, 56),
    vaulted(47, 48, 64),
    vaulted(48, 49, 72),
    vaulted(49, 51, 80),
    vaulted(52, 60, 64),
    vaulted(60, 61, 16),
    vaulted(61, 63, 0),
    vaulted(63, 64, 32),
  ],
  platforms: [
    { at: at(18), width: 80, top: 104, kind: 'tile', bare: true },
    { at: at(26), width: 64, top: 64, kind: 'tile', bare: true, roof: true },
    { at: at(30), width: 48, top: 80, kind: 'pdTerraceStageMid' },
    { at: at(43), width: 48, top: 80, kind: 'pdTerraceLintel' },
    // the camp's wall, to sit on
    { at: at(52), width: 48, top: 104, kind: 'tile', bare: true },
    // the terrace goes on over the fallen vault
    { at: at(60), width: 48, top: 64, kind: 'tile', bare: true, roof: true },
    { at: at(65), width: 48, top: 112, kind: 'pdTerraceStageHigh' },
    { at: at(64), width: 48, top: 80, kind: 'pdTerraceStageLow' },
  ],
  covers: [[at(37) - 8, 'terrace-loot-heap', { width: 46, height: 45 }]],
  breakables: [
    [214, 'sack'],
    [498, 'jar'],
    [718, 'limeBaskets', 'top'],
    [1002, 'fishTraps'],
  ],
  dress: TERRACES_DRESS,
  flood: {
    levels: [-16, -12, -6, 4, 14],
    floats: [
      [328, 'float-weeds'],
      [886, 'float-basket'],
    ],
  },
  waves: [
    // after him over the breach: one from the far side would stand in the pit under the terrace's end
    { kinds: ['poler', 'knife', 'sling'], at: at(11), from: 'left' },
    { ...surfaceIn(['diver', 'diver', 'knife'], DIVE_SPOTS), at: at(26) + 8 },
    {
      ...hideIn(['assassin', 'scrapper', 'shield', 'poler'], {
        cover: at(37) - 8,
        tell: WAGTAIL_TELL,
      }),
      at: at(36),
    },
    { kinds: ['oarsman', 'poler', 'bomber', 'jackal'], at: at(54) },
  ],
  exit: TERRACES_EXIT,
};
