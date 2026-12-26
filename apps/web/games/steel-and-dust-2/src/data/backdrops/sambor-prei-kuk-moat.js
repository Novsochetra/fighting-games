import { birdsAcross } from './sambor-prei-kuk-air.js';
import { front, landmark, plate } from './sambor-prei-kuk-layers.js';
import {
  candleLight,
  candlesLight,
  lampsOf,
  lightAt,
  torchLight,
} from './sambor-prei-kuk-lamps.js';
import { MOAT_WADE } from './sambor-prei-kuk-moat-water.js';
import { wideFar, wideMid, wideNear, wideWater } from './sambor-prei-kuk-wide-layers.js';
import { BUTTERFLIES } from './sambor-prei-kuk-wings.js';

const glow = (name, at, alpha) => lightAt(name, at, alpha, 0.08);

// two pictures of the light the water throws up into the causeway's arches, swelling in turn
const ARCH_LIGHT = ['mo-arch-light-a', 'mo-arch-light-b'].map((name) => ({
  ...{ name, x: 220, y: 150 },
  ...{ alpha: 0.6, pulse: 96, depth: 0.5, sway: { reach: 1.5, period: 150 } },
}));

// and on the culvert's back wall
const VAULT_LIGHT = ['mo-vault-light-a', 'mo-vault-light-b'].map((name) => ({
  ...{ name, x: 508, y: 150 },
  ...{ alpha: 0.7, pulse: 110, depth: 0.5, sway: { reach: 2, period: 170 } },
}));

// the moat's light off the water, cool in the causeway's arches and the culvert, and the lamps of
// the landing, the culvert's niche and the court warm over it
const MOAT_LAMPS = lampsOf([
  ...ARCH_LIGHT,
  ...VAULT_LIGHT,
  glow('water-wash', [490, 166], 0.35),
  ...candleLight(511, 190),
  glow('pool-lamp', [511, 198], 0.8),
  ...torchLight(128, 160, 0.5),
  ...candleLight(100, 168, 0.8),
  ...candlesLight(186, 136, 0.5),
  ...candleLight(844, 142),
  ...candlesLight(846, 168, 0.8),
  ...candleLight(866, 168),
  glow('ra-glow-small', [963, 176], 0.5),
  ...candlesLight(938, 152, 0.6),
  // on the tower's foot behind that row
  glow('wash-lamp', [940, 138], 0.42),
  ...torchLight(974, 152, 0.5),
]);

// the ravine's dust, blown in through the north gate and gone again before the tower
const HOT_DUST = {
  ...{ kind: 'seaTrails', plane: 'front', color: 'mote' },
  trails: [
    [168, 0.5, 0],
    [156, 0.7, 210],
    [178, 0.42, 330],
    [140, 0.6, 470],
  ].map(([y, speed, start]) => ({
    ...{ sprite: 'dust-wisp', from: 1230, to: 900, blend: 'source-over', alpha: 0.32 },
    ...{ y, speed, start, every: 640 },
  })),
};

// egrets far over the moat in an open line, white: the flock of dark marks other roads have drew two
// eyes and a mouth on this sky's one great cloud; `withLayers`, so they go out of sight behind the
// great trunks at both ends of the zone and not in the open sky
const SKEIN = {
  withLayers: true,
  ...birdsAcross(
    [
      {
        ...{ frames: [0, 1, 2, 3].map((beat) => `mo-skein-${beat}`), period: 9 },
        ...{ from: 700, to: -160, y: 50, speed: 0.6, every: 1500, start: 60 },
      },
    ],
    0.2,
  ),
};

const MOAT_AIR = [
  { kind: 'glints', plane: 'back', count: 18, top: 172, bottom: 196, drift: 0.6 },
  SKEIN,
  birdsAcross([{ from: -40, to: 860, y: 118, speed: 0.7, every: 1300, start: 40 }], 0.45, 'egret'),
  { kind: 'motes', plane: 'back', count: 10, drift: 0.4, top: 60, bottom: 170 },
  { kind: 'leaves', plane: 'front', count: 5, drift: 1.1, wind: 0.2, fleck: true },
  { ...BUTTERFLIES, count: 3, top: 110, bottom: 160, drift: 0.6 },
  HOT_DUST,
  MOAT_LAMPS,
  ...MOAT_WADE,
];

// the middle of the great trunk on the road out (`mo-exit-tree`): the scene ends behind it, so the ravine
// is there whole on its far side and nothing shows through anything else
const HANDOVER = 1226;

// on the road out a little of the ravine's dust comes over the tower, slowly, so it is never seen to
// fade: by the north gate its lamp is out and its boards are shut, and the gate's is the one door there
const TOWER = [
  landmark('moat-tower-late', 0.45, 458, { order: 0.459 }),
  landmark('moat-tower', 0.45, 458, { order: 0.46, fadeOut: [700, 1040] }),
];

export const MOAT_SCENE = {
  plate: plate('back-moat'),
  // the ravine's grade is half in by the last screen
  grade: { multiply: ['clear', 0.05], sun: ['sunGold', 0.1, 'left', 'round'], fadeOver: 380 },
  layers: [
    wideFar('moat-far'),
    wideMid('moat-mid'),
    landmark('moat-heat', 1, 860, { order: 0.44 }),
    wideNear('moat-near'),
    ...TOWER,
    wideWater('moat-water', {
      ride: false,
      offsetY: 158,
      ripple: { top: 20, amount: 1, period: 110 },
    }),
  ],
  // a second, nearer run of the same reeds and lotus, so a corner of the screen is seldom bare; both
  // sit low, under the wading fighters' feet
  fronts: [
    front('moat-front', { offsetY: 166 }),
    front('moat-front-b', { offsetY: 172, parallax: 1.5, shiftX: -520 }),
  ],
  ambient: MOAT_AIR,
  cutAt: HANDOVER,
};
