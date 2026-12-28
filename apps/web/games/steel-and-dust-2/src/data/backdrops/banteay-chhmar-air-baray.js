import { butterfly, dragonfly, leaf, leaping } from './banteay-chhmar-air-life.js';
import { BARAY_LIFE } from './banteay-chhmar-air-baray-life.js';
import { straws } from './banteay-chhmar-air-village.js';
import {
  DUSK,
  EGRET_FAR,
  EGRET_MID,
  falling,
  flight,
  flock,
  fluttering,
  loops,
  seq,
  play,
  SWALLOW,
} from './banteay-chhmar-air-make.js';

const SKY = [
  flight('back', 0.2, [
    ...flock(
      { frames: EGRET_FAR, from: [-20, 70], to: [580, 88], speed: 0.26, every: 2600, period: 6 },
      [
        [0, 0, 0],
        [-20, 9, 13],
        [-38, 2, 27],
        [-57, 13, 5],
      ],
    ),
  ]),
  flight('back', 0.45, [
    ...flock(
      {
        frames: EGRET_MID,
        from: [780, 74],
        to: [-30, 58],
        speed: 0.55,
        every: 2100,
        start: 1900,
        period: 5,
      },
      [
        [0, 0, 0],
        [34, 15, 21],
      ],
    ),
  ]),
  flight('back', 0.8, [
    {
      frames: SWALLOW,
      from: [-20, 92],
      to: [1000, 120],
      speed: 1.9,
      every: 760,
      bob: 9,
      period: 4,
    },
    {
      frames: SWALLOW,
      from: [1000, 104],
      to: [-20, 78],
      speed: 2.1,
      every: 940,
      start: 300,
      bob: 7,
      period: 4,
    },
  ]),
  flight('back', 0.3, [
    { frames: DUSK, from: [620, 62], to: [-20, 80], speed: 0.4, every: 3100, start: 700 },
  ]),
];

const WINGS = fluttering([
  butterfly('white', [92, 122]),
  butterfly('gold', [258, 164], { phase: 90 }),
  butterfly('white', [642, 96], { phase: 200 }),
  butterfly('gold', [876, 128], { phase: 40 }),
  butterfly('white', [1180, 132], { phase: 140 }),
  dragonfly('red', [388, 178]),
  dragonfly('blue', [708, 154], { phase: 130 }),
  dragonfly('red', [1112, 152], { phase: 60 }),
]);

const LEAVES = falling([
  leaf('dry', [-30, 62], { floor: 144, every: 520 }),
  leaf('gold', [28, 70], { floor: 176, every: 640, start: 200 }),
  leaf('dry', [872, 62], { floor: 152, every: 470, start: 90 }),
  leaf('gold', [1080, 88], { floor: 166, every: 390, start: 300 }),
  leaf('dry', [1176, 84], { floor: 152, every: 610, start: 40 }),
  ...straws([
    [300, 96, 0],
    [610, 84, 150],
    [940, 76, 330],
  ]),
]);

const WATER = loops('front', [
  leaping(388, 196, { rest: 70 }),
  leaping(1114, 170, { rest: 110, phase: 260 }),
]);

export const BARAY_AIR = {
  ambient: [{ kind: 'hideTell', plane: 'front' }, ...SKY, ...BARAY_LIFE, WATER, WINGS, LEAVES],
  behind: {
    // a great kite over the plain, its line held by somebody too far off to see
    'baray-zone-palms': [
      loops('back', [play('bz-kite', 8, { x: 150, foot: 108, parallax: 0.16, period: 11 })]),
    ],
    'baray-zone-near': [
      loops('back', [
        play('bc-smoke', 8, { x: 625, foot: 80, parallax: 0.42 }),
        ...[
          [70, 116],
          [236, 123],
          [404, 112],
          [560, 120],
        ].map(([x, y], i) =>
          play('bc-heat', 6, { x, y, parallax: 0.42, phase: i * 13, period: 9 }),
        ),
        play('bc-smoke', 8, { x: 690, foot: 62, parallax: 0.66, phase: 17 }),
        play('bz-oxen', 4, { x: 757, foot: 147, parallax: 0.66, period: 40 }),
      ]),
      flight('back', 0.42, [
        {
          frames: seq('bz-far-cart', 4),
          from: [-20, 114],
          to: [330, 117],
          speed: 0.12,
          every: 3600,
          start: 700,
          period: 14,
        },
      ]),
    ],
  },
};
