import { frames } from './neak-pean-air-kit.js';

const WIDE = 256;
const COPIES = [0, 1, 2];

const streaming = (names, y, { parallax, speed, alpha, blend }) =>
  COPIES.map((i) => ({
    frames: [names[i % names.length]],
    alpha,
    parallax,
    blend,
    path: { kind: 'stream', x: i * WIDE, y, speed, cycle: WIDE * COPIES.length, width: WIDE },
  }));

// long flat bands of morning haze round the row `y`, sliding for ever: behind all the scene's layers
// whatever plane it is asked on, so trees stand before it
export const haze = (y, { parallax = 0.05, speed = 0.02, alpha = 0.8 } = {}) =>
  streaming(frames('air-haze', 2), y, { parallax, speed, alpha }).map((band) => ({
    ...band,
    behindLayers: true,
  }));

const DASHES = [
  { size: 's', spread: 0.3 },
  { size: 'm', spread: 0.6 },
  { size: 'l', spread: 1 },
];

// the sun's road on the lake: dashes that come up and go out each on its own slow beat, short and
// crowded at the row `top`, longer and further apart toward `foot`. `x` is the sun's own column
export const sunRoad = (
  x,
  [top, foot],
  { count = 32, wide = 44, parallax = 0.03, alpha = 1 } = {},
) =>
  Array.from({ length: count }, (_, i) => {
    const near = ((i * 29) % count) / count;
    const { size, spread } = DASHES[Math.min(2, Math.floor(near * 3))];
    const aside = (((i * 47) % 31) / 30 - 0.5) * 2;
    const [dim, mid, full] = frames(`air-twinkle-${size}`, 3);

    return {
      frames: [
        'air-off',
        'air-off',
        dim,
        mid,
        full,
        full,
        mid,
        dim,
        'air-off',
        'air-off',
        'air-off',
      ],
      period: 7 + (i % 5),
      phase: i * 37,
      x: Math.round(x + aside * (6 + wide * spread * near)),
      y: Math.round(top + (foot - top) * near),
      parallax,
      alpha,
    };
  });
