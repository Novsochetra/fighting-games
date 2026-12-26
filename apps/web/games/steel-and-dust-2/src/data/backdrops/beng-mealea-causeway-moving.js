import { numbered } from './beng-mealea-frames.js';

// the light of the camp's fire and of the candles on their stones, each a picture that plays on its spot
const glowing = (name, frames, period, [x, y, alpha = 1]) => ({
  frames: numbered(`moat-${name}`, frames),
  period,
  x,
  y,
  blend: 'lighter',
  alpha,
});

export const ROAD_LOOPS = [
  glowing('firelight', 4, 7, [794, 165, 0.42]),
  glowing('candlelight', 3, 9, [-95, 158, 0.7]),
  glowing('candlelight', 3, 8, [556, 140, 0.7]),
];
