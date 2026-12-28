import { butterfly, dove, dragonfly, frog, leaf, myna } from './banteay-chhmar-air-life.js';
import { straws } from './banteay-chhmar-air-village.js';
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
  SWALLOW,
} from './banteay-chhmar-air-make.js';

// all behind the wall, as nothing flies across a carving
const SKY = [
  flight('back', 0.14, [
    ...flock(
      { frames: DUSK, from: [580, 68], to: [-20, 88], speed: 0.32, every: 2200, period: 5 },
      [
        [0, 0, 0],
        [21, 6, 13],
        [39, -4, 29],
        [62, 8, 7],
      ],
    ),
  ]),
  flight('back', 0.5, [
    {
      frames: EGRET_MID,
      from: [1000, 66],
      to: [-30, 96],
      speed: 0.7,
      every: 1900,
      start: 1500,
      period: 5,
    },
  ]),
  flight('back', 0.8, [
    {
      frames: SWALLOW,
      from: [-20, 96],
      to: [1500, 124],
      speed: 2.3,
      every: 900,
      bob: 12,
      period: 4,
    },
    {
      frames: SWALLOW,
      from: [1500, 130],
      to: [-20, 100],
      speed: 2,
      every: 1100,
      start: 500,
      bob: 8,
      period: 4,
    },
  ]),
];

const BIRDS = perched([
  myna(98, 152, 9),
  dove(168, 90, 4),
  dove(188, 90, 51),
  dove(536, 104, 20),
  myna(560, 152, 14),
  myna(1330, 104, 33),
  myna(1436, 96, 2),
  myna(1458, 96, 61),
  frog(740, 136, 8),
  frog(846, 136, 23),
  {
    x: 892,
    foot: 152,
    frames: seq('bc-monitor-rest', 4),
    period: 22,
    stalks: { from: 892, to: 932, speed: 0.18, rest: 230, frames: seq('bc-monitor', 4), period: 9 },
    flees: { near: 66, frames: seq('bc-monitor', 4), period: 3, vx: 1.4, vy: 0, ticks: 100 },
  },
]);

const GECKOS = perched(
  [
    [108, 150, 98, 0],
    [1112, 1134, 116, 90],
  ].map(([from, to, foot, phase]) => ({
    x: from,
    foot,
    phase,
    frames: ['dress/gecko-0'],
    stalks: { from, to, speed: 0.5, rest: 260, frames: seq('dress/gecko', 2), period: 5 },
  })),
);

const DRIPS = loops('front', [
  play('bc-drip', 12, { x: 92, foot: 198, period: 6 }),
  play('bc-drip', 12, { x: 254, foot: 198, period: 8, phase: 50 }),
  play('bc-drip', 12, { x: 402, foot: 186, period: 7, phase: 20 }),
]);

const SMOKE = loops('back', [
  play('bc-smoke', 8, { x: 866, foot: 134, period: 9 }),
  play('bc-motes', 8, { x: 372, y: 140, period: 13, alpha: 0.6 }),
]);

const WINGS = fluttering([
  butterfly('white', [110, 126], { gone: [260, 620] }),
  butterfly('gold', [330, 118], { phase: 80, gone: [260, 620] }),
  dragonfly('blue', [790, 156]),
  dragonfly('red', [812, 168], { phase: 90 }),
]);

const LEAVES = falling([
  leaf('green', [330, 46], { floor: 144, every: 540 }),
  leaf('dry', [560, 30], { floor: 152, every: 470, start: 130 }),
  leaf('green', [1010, 40], { floor: 152, every: 600, start: 320 }),
  leaf('dry', [1230, 30], { floor: 144, every: 510, start: 60 }),
  ...straws(
    [
      [1420, 60, 0],
      [1500, 70, 110],
      [1530, 52, 240],
    ],
    { every: 330, drift: -1.3 },
  ),
]);

export const GALLERY_AIR = {
  ambient: [{ kind: 'hideTell', plane: 'front' }, GECKOS, BIRDS, SMOKE, DRIPS, WINGS, LEAVES],
  behind: { 'gallery-carved': SKY },
};
