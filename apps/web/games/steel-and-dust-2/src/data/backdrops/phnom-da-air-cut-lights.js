import { four } from './phnom-da-air-cut-water.js';

// each halo by its flame, the middle of its picture
const lampAt = (x, y, alpha) => ({ name: 'halo-lamp', x, y: y - 23, alpha, flicker: 0.2 });
const candleAt = (x, y) => ({ name: 'halo-candle', x, y: y - 13, alpha: 0.65, flicker: 0.2 });
const sillAt = (x, row) => ({ name: 'pool-lamp', x, y: row - 3, width: 22, height: 6, alpha: 0.6 });

// the flood's own light on the stones of the gallery and under the yard: four pictures on one spot
// that fade into each other
const ripplesAt = (x, y, alpha) =>
  four('water-light-band').map((name) => ({ name, x, y, alpha, pulse: 120 }));

const RIPPLES = ripplesAt(132, 140, 0.3);

const NICHE = { x: 1071, foot: 114 };
const FLAMES = [0, 1, 2, 3, 4, 5].map((frame) => `dress/cut-flame-${frame}`);

export const CUT_LIGHTS = {
  kind: 'lightSprites',
  plane: 'road',
  lights: [
    candleAt(40, 115),
    lampAt(44, 116, 0.5),
    lampAt(104, 158, 0.9),
    // and what lies of it on the boat's side
    { name: 'pool-lamp', x: 140, y: 161, width: 60, height: 12, alpha: 0.45, flicker: 0.2 },
    lampAt(417, 154, 0.45),
    lampAt(684, 118, 0.9),
    { name: 'pool-lamp', x: 684, y: 146, alpha: 0.7 },
    // and on the crate it stands by, on the ramp's last tread
    { name: 'pool-lamp', x: 652, y: 139, width: 40, height: 9, alpha: 0.5 },
    ...RIPPLES,
    { name: 'halo-fire', x: 848, y: 48, alpha: 0.36, flicker: 0.2 },
    { name: 'pool-fire', x: 848, y: 113, width: 76, height: 13, alpha: 0.24, flicker: 0.2 },
    candleAt(NICHE.x, NICHE.foot - 6),
    sillAt(NICHE.x, NICHE.foot),
  ],
};

// the yard's candle, the trunk's torn roots, and the shade every roof of the cut throws on the stone under it
export const CUT_LAID = {
  kind: 'loops',
  plane: 'road',
  loops: [
    { frames: ['dress/cut-lit-tops'], x: 576, y: 96 },
    { frames: ['dress/cut-trunk-roots'], x: 284, y: 96 },
    { frames: FLAMES, ...NICHE, period: 7 },
    { frames: ['dress/cut-under-bench'], x: 128, y: 122 },
    { frames: ['dress/cut-under-arch'], x: 520, y: 140 },
    { frames: ['dress/cut-under-spur'], x: 680, y: 76 },
    { frames: ['dress/cut-under-camp'], x: 856, y: 130 },
  ],
};

// what stands near a flame is lit by it: a gain on whatever is drawn there, stone, canoe, sacks and
// fighters alike, that leaves its blacks black
const warmthAt = (name, x, y, period) => ({
  frames: [0, 1, 0, 2, 0, 2, 1].map((frame) => `cut-warm-${name}-${frame}`),
  x,
  y,
  period,
  phase: x,
  blend: 'color-dodge',
});

export const CUT_WARMTH = {
  kind: 'loops',
  plane: 'front',
  loops: [
    warmthAt('candle', 40, 92, 9),
    warmthAt('gallery', 112, 104, 13),
    warmthAt('candle', 417, 126, 13),
    warmthAt('lamp', 684, 74, 13),
    warmthAt('fire', 850, 60, 7),
    warmthAt('candle', NICHE.x, 86, 9),
  ],
};

// the storm: sheet lightning inside the cloud, one flash every four to eleven seconds, and for as
// long as it lasts a pale rim on what stands against the sky and pale streaks on the flood
const STORM = { period: 450, soft: true };
const rimOf = (name, x, y, alpha) => ({ name: `dress/${name}`, x, y, alpha, flash: STORM });

// twice a minute it strikes near, in the same moment as the light in the cloud: the bolt inside the rain,
// the tower sharp through it, the wet stone white for a few hard frames
const STRIKE = { period: STORM.period, every: 4 };
const struck = (name, x, y, alpha) => ({ ...rimOf(name, x, y, alpha), flash: STRIKE });

export const CUT_STORM = [
  {
    kind: 'cloudFlash',
    plane: 'back',
    ...STORM,
    x: 90,
    y: -22,
    width: 220,
    height: 96,
    alpha: 0.95,
    wash: 0.09,
    sprite: 'cut-flash',
  },
  {
    kind: 'lightSprites',
    plane: 'back',
    lights: [
      { ...struck('cut-bolt', 196, 0, 1), parallax: 0.04 },
      { ...struck('cut-strike-tower', 458, 0, 0.7), parallax: 0.2 },
      { ...rimOf('cut-strike-tower', 458, 0, 0.3), parallax: 0.2 },
    ],
  },
  {
    kind: 'lightSprites',
    plane: 'road',
    lights: [
      struck('cut-strike-stone', 576, 64, 0.9),
      rimOf('cut-rim-crane', 506, 31, 1),
      rimOf('cut-rim-fig', 410, 13, 0.6),
      rimOf('cut-rim-yard', 876, 0, 0.45),
      rimOf('cut-rim-gully', 317, 0, 0.45),
      rimOf('cut-rim-tops', 576, 64, 0.95),
      rimOf('cut-rim-fall', 320, 64, 0.8),
      rimOf('cut-rim-strands', 730, 71, 0.8),
    ],
  },
];

export const CUT_FLOOD_FLASH = {
  kind: 'lightSprites',
  plane: 'front',
  lights: [192, 576, 960].map((x) => rimOf('cut-rim-flood', x, 172, 0.85)),
};

export const CUT_LIGHTS_FX = [
  ...FLAMES,
  ...['fire', 'lamp', 'gallery', 'candle'].flatMap((name) =>
    [0, 1, 2].map((frame) => `cut-warm-${name}-${frame}`),
  ),
  'dress/cut-lit-tops',
  'dress/cut-trunk-roots',
  ...['bench', 'arch', 'spur', 'camp'].map((name) => `dress/cut-under-${name}`),
  ...['bolt', 'strike-tower', 'strike-stone'].map((name) => `dress/cut-${name}`),
  ...['crane', 'fig', 'yard', 'gully', 'flood', 'tops', 'fall', 'strands'].map(
    (name) => `dress/cut-rim-${name}`,
  ),
];
