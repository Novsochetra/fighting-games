import { dragonfly, leaping } from './banteay-chhmar-air-life.js';
import { ducks } from './banteay-chhmar-air-village.js';
import {
  EGRET,
  EGRET_FAR,
  EGRET_MID,
  flight,
  flock,
  fluttering,
  loops,
  play,
  SWALLOW,
} from './banteay-chhmar-air-make.js';

const HOMING = [
  flight('back', 0.14, [
    ...flock(
      { frames: EGRET_FAR, from: [640, 74], to: [-20, 90], speed: 0.34, every: 1800, period: 6 },
      [
        [0, 0, 0],
        [19, 7, 14],
        [37, 14, 27],
        [52, 4, 39],
        [74, 12, 6],
        [90, 2, 20],
      ],
    ),
  ]),
  flight('back', 0.5, [
    ...flock(
      {
        frames: EGRET_MID,
        from: [960, 112],
        to: [-30, 72],
        speed: 0.75,
        every: 1500,
        start: 1100,
        period: 5,
      },
      [
        [0, 0, 0],
        [36, 12, 19],
        [68, -6, 8],
      ],
    ),
  ]),
  flight('front', 1.1, [
    { frames: EGRET, from: [1500, 80], to: [-40, 118], speed: 1.3, every: 2300, start: 1800 },
  ]),
  flight('front', 0.9, [
    {
      frames: SWALLOW,
      from: [-20, 160],
      to: [1100, 172],
      speed: 2.1,
      every: 720,
      bob: 10,
      period: 4,
    },
  ]),
];

// the tower they stand on is painted on `moat-near`, so they keep to that plane
const TOWER = loops('back', [
  play('bc-egret-stand', 2, { x: 374, foot: 107, parallax: 0.62, period: 74 }),
  play('bc-egret-stand', 3, {
    x: 451,
    foot: 106,
    parallax: 0.62,
    period: 58,
    phase: 90,
    flip: true,
  }),
]);

// on the lotus's plane, so the boat and the near water pass before them
const DUCKS = [
  [
    [420, 300],
    [
      { behind: 16, sink: 4 },
      { behind: 30, sink: 5 },
    ],
  ],
  [[690, 760], [{ behind: 15, sink: 4 }]],
].map(([ends, brood]) => ducks(ends, brood, { row: 166, parallax: 0.85 }, 'back'));

const WINGS = fluttering([
  dragonfly('red', [236, 166]),
  dragonfly('blue', [690, 170], { phase: 90 }),
  dragonfly('red', [1010, 158], { phase: 40 }),
]);

const WATER = loops('front', [
  leaping(96, 202, { rest: 50 }),
  leaping(470, 209, { rest: 90, phase: 180 }),
  leaping(930, 204, { rest: 70, phase: 330 }),
]);

export const MOAT_AIR = {
  ambient: [...HOMING, TOWER, ...DUCKS, WATER, WINGS],
};
