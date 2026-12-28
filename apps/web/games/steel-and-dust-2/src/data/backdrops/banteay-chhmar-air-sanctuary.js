import { butterfly, moth } from './banteay-chhmar-air-life.js';
import {
  DUSK,
  EGRET_FAR,
  EGRET_MID,
  fireflies,
  flight,
  flock,
  fluttering,
  SWALLOW,
} from './banteay-chhmar-air-make.js';

const LOST = flight('back', 0.12, [
  ...flock({ frames: DUSK, from: [430, 66], to: [-20, 92], speed: 0.24, every: 2100, period: 6 }, [
    [0, 0, 0],
    [26, 9, 19],
  ]),
]);

const LIGHTS = fireflies([
  { x: 46, y: 112, rx: 90, ry: 46, count: 7 },
  { x: 342, y: 108, rx: 90, ry: 46, count: 7, sync: 3 },
]);

const MOTHS = fluttering(
  [moth(157, 145), moth(261, 145, { phase: 40 }), moth(209, 132, { phase: 90 })],
  { plane: 'back' },
);

const RETURN = [
  flight('back', 0.2, [
    ...flock(
      { frames: EGRET_FAR, from: [-20, 92], to: [420, 62], speed: 0.45, every: 1100, period: 6 },
      [
        [0, 0, 0],
        [-18, 8, 13],
        [-33, -2, 29],
        [-52, 10, 6],
        [-70, 3, 41],
      ],
    ),
  ]),
  flight('back', 0.5, [
    { frames: EGRET_MID, from: [-30, 108], to: [430, 70], speed: 0.8, every: 700, period: 5 },
  ]),
  flight('front', 1, [
    {
      frames: SWALLOW,
      from: [-20, 90],
      to: [420, 118],
      speed: 2.1,
      every: 380,
      bob: 11,
      period: 4,
    },
  ]),
  fluttering([butterfly('white', [96, 130]), butterfly('gold', [300, 122], { phase: 70 })]),
];

export const SANCTUARY_AIR = { ambient: [LOST, LIGHTS, MOTHS], afterBoss: RETURN };
