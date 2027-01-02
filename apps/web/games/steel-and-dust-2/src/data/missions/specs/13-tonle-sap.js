import { FLOATING_MARKET } from './13-tonle-sap-market.js';
import { BOAT_CHASE } from './13-tonle-sap-chase.js';
import { DROWNED_FOREST } from './13-tonle-sap-forest.js';
import { CRASH_POOL } from './13-tonle-sap-pool.js';
import { STILT_VILLAGE } from './13-tonle-sap-village.js';
import { THE_WRECK } from './13-tonle-sap-wreck.js';

// from a gatehouse on the great lake in the rainy season: a village on its stilts in a golden
// evening and its market on moored rafts as the lanterns are lit, a chase over the open water from
// boat to boat in the last light, the raiders racing in on engine boats of their own, a forest
// that stands drowned in the mist, the broken hull of the ship that fell from the stars, its engine
// still warm, and in the pool it crashed into, under a storm, the one who came with it
export const TONLE_SAP = {
  name: 'Tonle Sap',
  theme: 'tonleSap',
  boss: 'pressureKing',
  reinforcements: ['assassin', 'sling', 'knife'],
  // one in the middle of every zone, and one on the quiet way to the boss
  crates: [...Array(5).fill(['sword', 'ration']).flat(), 'ration'],
  props: [],
  lakeProps: 'tonleSap',
  raidersFindAWay: true,
  entry: 'stiltGateOut',
  endWall: 'tonleSapDoor',
  // the jetty's first steps are broken by water, so moves are shown on the market's quiet pier
  demoFrom: 3186,
  zones: [STILT_VILLAGE, FLOATING_MARKET, BOAT_CHASE, DROWNED_FOREST, THE_WRECK, CRASH_POOL],
};
