import { drawFirstStars } from './first-stars.js';
import { drawSoftLights } from './soft-lights.js';

// light that keeps its place and may hang on something in the fight: round painted lamps, and in the sky
export const STILL_LIGHTS = {
  softLights: { draw: drawSoftLights, color: 'softLights' },
  firstStars: { draw: drawFirstStars, color: 'stars' },
};
