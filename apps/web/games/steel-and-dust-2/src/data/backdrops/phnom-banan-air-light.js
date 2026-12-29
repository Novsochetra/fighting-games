import { frames } from './phnom-banan-air-kit.js';

// how far the middle of each beam's picture stands right of the middle of its own top
const LEAN = {
  gold: 55,
  'gold-thin': 41,
  mouth: 77,
  mint: 45,
  'mint-thin': 33,
  cold: 34,
  'cold-thin': 23,
};

// a soft beam let in at (`x`, `y`), the middle of its top, breathing slowly; it falls to the right
export const shaft = (name, x, y, { alpha = 0.85, pulse = 560, parallax = 1 } = {}) => ({
  name: `air-shaft-${name}`,
  x: x + LEAN[name],
  y,
  alpha,
  pulse,
  parallax,
});

// the long low light of the evening, from the left: its top left corner at (x, y)
export const ray = (name, x, y, { alpha = 0.8, pulse = 700, parallax = 1 } = {}) => ({
  name: `air-ray-${name}`,
  x: x + (name === 'evening' ? 75 : 108),
  y,
  alpha,
  pulse,
  parallax,
});

// the light round a lamp, a candle or a crystal that is painted, or the pool it throws on a floor
export const glowing = (name, x, y, { flicker = 0.1, alpha = 1, parallax = 1 } = {}) => ({
  name: `air-${name}`,
  x,
  y,
  flicker,
  alpha,
  parallax,
});

// sun through leaves on a floor whose top row is `floor`, its left end at x
export const dapple = (x, floor, { kind = 'a', phase = 0, alpha = 0.8 } = {}) => ({
  frames: frames(`air-dapple-${kind}`, 8),
  period: 11,
  phase,
  x: x + 36,
  y: floor - 5,
  alpha,
  blend: 'lighter',
});

// a basin's light thrown up on the rock over it: `x` its left end, `foot` the row of its lowest
export const causticRoof = (x, foot, { phase = 0, alpha = 1, parallax = 1 } = {}) => ({
  frames: frames('air-caustroof', 8),
  period: 9,
  phase,
  x: x + 48,
  y: foot - 40,
  alpha,
  parallax,
  blend: 'lighter',
});

// a thread of smoke that goes straight up from (x, foot)
export const smoke = (x, foot, { phase = 0, alpha = 0.75, parallax = 1 } = {}) => ({
  frames: frames('air-smoke', 8),
  period: 9,
  phase,
  x,
  foot,
  alpha,
  parallax,
});

// spray hanging low where a fall lands, its foot on the water
export const mist = (x, foot, { phase = 0, alpha = 1, parallax = 1 } = {}) => ({
  frames: frames('air-mist', 8),
  period: 10,
  phase,
  x,
  foot,
  alpha,
  parallax,
});

// specks of dust turning in a beam, inside `wide` by the rows `top` to `foot`
export const motes = (name, x, [top, foot], { count = 8, wide = 40, parallax = 1 } = {}) =>
  Array.from({ length: count }, (_, i) => ({
    frames: [`air-mote${name}`],
    blend: 'lighter',
    alpha: 0.45 + (i % 3) * 0.25,
    parallax,
    path: {
      kind: 'wander',
      x: x + ((i * 37 + 11) % wide),
      y: top + ((i * 61 + 17) % (foot - top)),
      reach: [8, 7],
      pace: 640 + i * 97,
      start: i * 131,
    },
  }));
