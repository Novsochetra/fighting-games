import { numbered } from './beng-mealea-frames.js';

export const LANDING_WATER = numbered('crossing-landing-water', 3);

// the moat goes on under the ferry's far stage and before the quay. A zone's air ends where its road does, and
// the quay lies across the end of the crossing's: the field after it plays this too, `zone` px further on
export const landingWater = (zone) => ({
  kind: 'loops',
  plane: 'front',
  loops: [{ frames: LANDING_WATER, x: 876 - zone, foot: 217, period: 15 }],
});
