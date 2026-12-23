import { numbered, ordered } from './beng-mealea-frames.js';

// a drop gathers under the roof, falls and rings in the rain water; it rests a long while between
const drip = (x, y, phase) => ({
  frames: [...numbered('drip-short', 9), ...Array(9).fill('drip-short-0')],
  x,
  y,
  period: 6,
  phase,
  blend: 'source-over',
});
const ring = (x, y, phase) => ({
  frames: [...numbered('ring-flood', 6), ...Array(12).fill('ring-flood-5')],
  x,
  y,
  period: 6,
  phase,
  blend: 'source-over',
  alpha: 0.8,
});

// the rain water as it draws away from the foot of a jar and comes back to it
const lap = (x, y, phase) => ({
  frames: ordered('ring-flood', '12343211'),
  x,
  y,
  period: 17,
  phase,
  blend: 'source-over',
  alpha: 0.7,
});

// what stands on the gallery's paving finds the joints of its foundation and runs down them
const seep = (x, phase, y = 187) => ({
  frames: numbered('trickle-cool', 4),
  x,
  y,
  period: 7,
  phase,
  blend: 'source-over',
  alpha: 0.75,
});

// the dust that comes up through the cracks of the ridge that gives way and hangs a moment in the sun
const breath = (x, y, phase, flip) => ({
  frames: [...numbered('dust-small', 7), ...Array(14).fill('dust-small-6')],
  x,
  foot: y,
  period: 7,
  phase,
  flip,
  blend: 'source-over',
  alpha: 0.9,
});

const motes = (x, y, phase, flip) => ({
  frames: numbered('dress/roofs-motes', 8),
  x,
  y,
  period: 14,
  phase,
  flip,
  blend: 'source-over',
  alpha: 0.85,
});

export const ROOFS_LOOPS = [
  {
    frames: numbered('smoke', 8),
    x: 801,
    foot: 88,
    period: 9,
    blend: 'source-over',
    alpha: 0.7,
  },
  motes(232, 134, 0),
  motes(790, 146, 40),
  motes(896, 126, 20, true),
  motes(1050, 160, 60, true),
  drip(536, 150, 0),
  ring(536, 192, -42),
  drip(584, 150, 70),
  ring(584, 192, 28),
  lap(560, 193, 9),
  drip(404, 138, 40),
  seep(353, 0),
  seep(416, 13),
  // what the kerb of the second bay no longer holds back
  seep(539, 7, 203),
  seep(591, 22, 203),
  // and what stands in the last gallery runs over its kerb
  seep(960, 5, 207),
  seep(1115, 19, 207),
  breath(1032, 145, 0),
  breath(1066, 146, -70, true),
  {
    frames: numbered('dress/roofs-watch-cloth', 6),
    x: 56,
    y: 36,
    period: 11,
    blend: 'source-over',
  },
  // the candle somebody has lit in the shrine, and the lamp left in the crypt
  { frames: numbered('flame-candle', 6), x: 482, foot: 155, period: 6, blend: 'source-over' },
  { frames: numbered('flame-candle', 6), x: 316, foot: 199, period: 7, blend: 'source-over' },
];
