import { buildBank } from './temple-bank.js';
import { buildFaceTower, buildFacesBase } from './temple-faces.js';
import { buildGateHouse, buildTrioBase, buildWestGate } from './temple-gate.js';
import { buildGreatCourt, buildGreatGallery, buildGreatHeart } from './temple-great.js';
import { buildSugarPalm } from './temple-palm.js';
import { buildPrang, buildSmallPrang } from './temple-prang.js';
import { buildPyramidHigh, buildPyramidLow } from './temple-pyramid.js';
import { buildFig, buildRuin } from './temple-ruin.js';
import { buildBridge, buildLanding, buildNaga, buildWalk } from './temple-walk.js';

export const TEMPLE_PROPS = {
  greatGallery: { build: buildGreatGallery, reach: 6100, radius: 330 },
  greatCourt: { build: buildGreatCourt, reach: 6100, radius: 330 },
  greatHeart: { build: buildGreatHeart, reach: 6100, radius: 200 },
  prang: { build: buildPrang, reach: 6100, radius: 1 },
  prangSmall: { build: buildSmallPrang, reach: 5600, radius: 1 },
  westGate: { build: buildWestGate, reach: 5000, radius: 130 },
  gateHouse: { build: buildGateHouse, reach: 3800, radius: 26 },
  trioBase: { build: buildTrioBase, reach: 4200, radius: 78 },
  facesBase: { build: buildFacesBase, reach: 5000, radius: 150 },
  faceTower: { build: buildFaceTower, reach: 5000, radius: 1 },
  pyramid: { build: buildPyramidLow, reach: 5000, radius: 90 },
  pyramidHigh: { build: buildPyramidHigh, reach: 5400, radius: 95 },
  ruin: { build: buildRuin, reach: 4000, radius: 1 },
  fig: { build: buildFig, reach: 3400, radius: 48 },
  walk: { build: buildWalk, reach: 3800, radius: 24 },
  bank: { build: buildBank, reach: 3400, radius: 24 },
  landing: { build: buildLanding, reach: 2600, radius: 26 },
  naga: { build: buildNaga, reach: 2400, radius: 12 },
  bridge: { build: buildBridge, reach: 4200, radius: 75 },
  sugarPalm: { build: buildSugarPalm, reach: 3000, radius: 25, sway: 0.35 },
};
