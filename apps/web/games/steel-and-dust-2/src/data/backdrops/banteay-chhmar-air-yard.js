import { dove, frog, leaf, moth, myna } from './banteay-chhmar-air-life.js';
import {
  DUSK,
  EGRET_MID,
  falling,
  flight,
  flock,
  fluttering,
  loops,
  perched,
  play,
  seq,
} from './banteay-chhmar-air-make.js';

const HOMING = [
  flight('back', 0.6, [
    ...flock(
      {
        frames: EGRET_MID,
        from: [470, 76],
        to: [-30, 60],
        speed: 0.55,
        every: 1400,
        start: 60,
        period: 5,
      },
      [
        [0, 0, 0],
        [28, 11, 17],
        [57, 3, 33],
      ],
    ),
  ]),
  flight('back', 0.15, [
    ...flock(
      {
        frames: DUSK,
        from: [520, 66],
        to: [-20, 80],
        speed: 0.3,
        every: 2000,
        start: 900,
        period: 5,
      },
      [
        [0, 0, 0],
        [23, 7, 11],
        [44, -3, 25],
      ],
    ),
  ]),
];

const MOTHS = fluttering(
  [
    [303, 100],
    [521, 106],
    [775, 98],
  ].map(([x, y], i) => moth(x + 2, y, { phase: i * 31 })),
  { plane: 'back', parallax: 0.7 },
);

const SMOKE = loops('back', [play('bc-smoke', 8, { x: 316, foot: 100, parallax: 0.4 })]);

const BENCH_DUST = loops('front', [
  play('bc-motes', 8, { x: 830, y: 96, period: 12, alpha: 0.7 }),
  play('bc-motes', 8, { x: 460, y: 96, period: 14, alpha: 0.7, phase: 40 }),
  play('bc-drip', 12, { x: 648, foot: 184, period: 6 }),
  play('bc-drip', 12, { x: 700, foot: 184, period: 7, phase: 40 }),
]);

const BIRDS = perched([
  myna(76, 152, 21),
  dove(452, 112, 6),
  dove(470, 112, 44),
  frog(618, 168, 5),
  myna(986, 144, 30),
]);

const GECKOS = perched([
  {
    x: 780,
    foot: 180,
    frames: ['dress/gecko-0'],
    stalks: {
      from: 780,
      to: 840,
      speed: 0.45,
      rest: 240,
      frames: seq('dress/gecko', 2),
      period: 5,
    },
  },
]);

const LEAVES = falling([
  leaf('dry', [74, 40], { floor: 152, every: 560 }),
  leaf('dry', [560, 30], { floor: 168, every: 620, start: 250 }),
  leaf('gold', [1080, 40], { floor: 152, every: 500, start: 90 }),
]);

export const YARD_AIR = {
  ambient: [
    { kind: 'hideTell', plane: 'front' },
    ...HOMING,
    MOTHS,
    SMOKE,
    GECKOS,
    BIRDS,
    BENCH_DUST,
    LEAVES,
  ],
};
