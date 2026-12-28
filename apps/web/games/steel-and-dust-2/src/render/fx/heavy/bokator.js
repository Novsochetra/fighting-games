import { BOKATOR_PARTICLE_DRAWS } from './bokator-particles.js';

// what the Bokator's heavies draw beyond what every Shade's share is particle kinds of its own; his
// fire is painted strips (data/fight-trails/bokator.js), always behind him
export const BOKATOR_HEAVY_RENDER = {
  particles: BOKATOR_PARTICLE_DRAWS,
  under: null,
  over: null,
};
