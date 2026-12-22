import { describe, expect, it } from 'vitest';

import { DEADWOOD_PARTICLE_DRAWS } from '../../../src/render/fx/deadwood-particles.js';
import { HEAVY_PARTICLE_DRAWS } from '../../../src/render/fx/heavy/index.js';
import { RUBBLE_PARTICLE_DRAWS } from '../../../src/render/fx/rubble-particles.js';
import { SEA_PARTICLE_DRAWS } from '../../../src/render/fx/sea-particles.js';
import { HEAVY_PARTICLE_MOVERS } from '../../../src/sim/fx/heavy/index.js';
import { RUBBLE_MOVERS } from '../../../src/sim/fx/rubble.js';
import { SEA_PARTICLE_MOVERS } from '../../../src/sim/fx/sea-spray.js';

const DRAWS = [
  HEAVY_PARTICLE_DRAWS,
  SEA_PARTICLE_DRAWS,
  RUBBLE_PARTICLE_DRAWS,
  DEADWOOD_PARTICLE_DRAWS,
];
const MOVERS = [HEAVY_PARTICLE_MOVERS, SEA_PARTICLE_MOVERS, RUBBLE_MOVERS];

// the dead tree's splinters once took the name of a boat deck's, whose draw then crashed at Koh Rong
describe('the kinds of particles', () => {
  it.each([
    ['drawn', DRAWS],
    ['moved', MOVERS],
  ])('are each %s by one family alone', (_, families) => {
    const kinds = families.flatMap(Object.keys);

    expect(new Set(kinds).size).toBe(kinds.length);
  });
});
