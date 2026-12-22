import { buildFall } from './fall.js';
import { buildPalm } from './palm.js';
import { buildBoulder } from './rocks.js';
import { buildBoat, buildHut } from './village.js';

// reach: metres from which a copy is drawn. radius: metres it takes up at size 1.
export const ISLAND_PROPS = {
  palm: {
    build: () => buildPalm({ tall: 13, lean: 3.4, fronds: 8, long: 6.6, droop: 1.4 }),
    reach: 1500,
    radius: 14,
    sway: 1,
  },
  palmTall: {
    build: () => buildPalm({ tall: 18, lean: -2.2, fronds: 9, long: 7, droop: 2 }),
    reach: 1500,
    radius: 18,
    sway: 1,
  },
  boulder: { build: () => buildBoulder(5, false), reach: 1500, radius: 1 },
  boulderPale: { build: () => buildBoulder(17, true), reach: 1500, radius: 1 },
  fall: { build: buildFall, reach: 5000, radius: 1 },
  hut: { build: buildHut, reach: 1800, radius: 8 },
  boat: { build: buildBoat, reach: 2600, radius: 15 },
};
