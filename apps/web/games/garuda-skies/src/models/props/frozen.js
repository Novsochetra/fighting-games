import {
  buildArch,
  buildGrowler,
  buildPinnacle,
  buildTabular,
  buildWedge,
} from './frozen-bergs.js';
import { buildCabin, buildLighthouse } from './frozen-camp.js';
import { buildCave } from './frozen-cave.js';
import { buildPine } from './frozen-pine.js';

export const FROZEN_PROPS = {
  bergTabular: { build: buildTabular, reach: 9000, radius: 3 },
  bergWedge: { build: buildWedge, reach: 8000, radius: 2.4 },
  bergPinnacle: { build: buildPinnacle, reach: 8000, radius: 1.6 },
  bergArch: { build: buildArch, reach: 9000, radius: 2 },
  growler: { build: () => buildGrowler(5), reach: 2200, radius: 1.3 },
  growlerFlat: { build: () => buildGrowler(31), reach: 2200, radius: 1.3 },
  iceCave: { build: buildCave, reach: 6000, radius: 1.4 },
  pine: { build: () => buildPine(6, 0.36), reach: 1300, radius: 1 },
  pineSnowed: { build: () => buildPine(6, 0.6), reach: 1300, radius: 1 },
  cabin: { build: buildCabin, reach: 2600, radius: 8 },
  lighthouse: { build: buildLighthouse, reach: 6000, radius: 28 },
};
