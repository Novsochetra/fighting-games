import {
  butterfly,
  dragonfly,
  frog,
  leaf,
  leaping,
  myna,
  stalker,
} from './banteay-chhmar-air-life.js';
import {
  EGRET_FAR,
  EGRET_MID,
  falling,
  flight,
  flock,
  fluttering,
  loops,
  perched,
  play,
  seq,
  SWALLOW,
} from './banteay-chhmar-air-make.js';

const SKY = [
  flight('back', 0.14, [
    ...flock(
      { frames: EGRET_FAR, from: [620, 66], to: [-20, 84], speed: 0.3, every: 2300, period: 6 },
      [
        [0, 0, 0],
        [22, 8, 17],
        [41, -3, 31],
        [60, 10, 9],
        [83, 5, 44],
      ],
    ),
  ]),
  flight('back', 0.4, [
    ...flock(
      {
        frames: EGRET_MID,
        from: [-30, 122],
        to: [860, 100],
        speed: 0.6,
        every: 1700,
        start: 1500,
        period: 5,
      },
      [
        [0, 0, 0],
        [-31, 8, 23],
        [-66, -4, 11],
      ],
    ),
  ]),
  flight('front', 0.9, [
    {
      frames: SWALLOW,
      from: [-20, 150],
      to: [1150, 166],
      speed: 2.2,
      every: 800,
      bob: 12,
      period: 4,
    },
    {
      frames: SWALLOW,
      from: [1150, 90],
      to: [-20, 132],
      speed: 1.8,
      every: 990,
      start: 420,
      bob: 9,
      period: 4,
    },
  ]),
];

// a myna and a frog of this road's own size beside a man
const [SITS, PECKS, LOOKS] = seq('dress/cz-myna', 3);

const smallMyna = (x, foot, phase) => {
  const bird = myna(x, foot, phase);

  return {
    ...bird,
    frames: [SITS, SITS, PECKS, SITS, LOOKS, SITS, PECKS, PECKS],
    flees: { ...bird.flees, frames: seq('dress/cz-myna-flight', 8) },
  };
};

const smallFrog = (x, foot, phase) => {
  const one = frog(x, foot, phase);
  const [leaps, lands] = seq('dress/cz-frog-leap', 2);

  return {
    ...one,
    frames: seq('dress/cz-frog', 2),
    flees: { ...one.flees, frames: [leaps, leaps, lands] },
  };
};

const BIRDS = perched([
  smallMyna(206, 95, 8),
  smallMyna(219, 95, 60),
  stalker([404, 476], 176, { sink: 5 }),
  stalker([592, 552], 176, { sink: 5, phase: 310 }),
  smallFrog(512, 168, 3),
  smallMyna(884, 42, 45),
  smallMyna(966, 46, 13),
  smallMyna(976, 46, 90),
  smallFrog(1104, 160, 40),
]);

const WINGS = fluttering([
  dragonfly('blue', [430, 158]),
  dragonfly('red', [620, 150], { phase: 140 }),
  dragonfly('blue', [760, 172], { phase: 60 }),
  butterfly('white', [24, 140]),
  butterfly('gold', [1088, 128], { phase: 170 }),
]);

const LEAVES = falling([
  leaf('green', [-70, 60], { floor: 136, every: 560 }),
  leaf('dry', [-20, 70], { floor: 174, every: 480, start: 220 }),
  leaf('gold', [716, 66], { floor: 136, every: 430, start: 100 }),
  leaf('green', [760, 60], { floor: 128, every: 610, start: 330 }),
]);

const WATER = loops('front', [
  leaping(742, 186, { rest: 60 }),
  leaping(1122, 186, { rest: 120, phase: 300 }),
]);

const FALLS = loops(
  'back',
  [
    ['a', 435, 0],
    ['b', 498, 2],
    ['c', 558, 1],
  ].map(([arch, x, turn]) =>
    play(`bc-arch-${arch}`, 4, { x, y: 90, parallax: 0.62, period: 5, phase: turn * 5 }),
  ),
);

export const CAUSEWAY_AIR = {
  ambient: [{ kind: 'hideTell', plane: 'front' }, ...SKY, BIRDS, WATER, WINGS, LEAVES],
  behind: { 'causeway-near': [FALLS] },
};
