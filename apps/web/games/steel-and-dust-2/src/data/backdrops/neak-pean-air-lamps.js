import { frames } from './neak-pean-air-kit.js';

// a flame's amber broken on the water whose line is the row `y`, or that has reached (x) wherever it
// stands (`onWater`)
export const shine = (x, y, { phase = 0, alpha = 0.7, onWater = false } = {}) => ({
  frames: frames('air-shine', 4),
  period: 9,
  phase,
  x,
  y: onWater ? 1 : y,
  alpha,
  onWater,
});
