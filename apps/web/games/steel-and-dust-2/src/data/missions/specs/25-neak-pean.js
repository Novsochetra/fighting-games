import { DROWNED_CAUSEWAY } from './25-neak-pean-causeway.js';
import { THE_CONDUIT } from './25-neak-pean-conduit.js';
import { RIVER_CREW } from './25-neak-pean-crew.js';
import { BARAYS_EDGE } from './25-neak-pean-edge.js';
import { THE_GALLOP } from './25-neak-pean-gallop.js';
import { THE_ISLAND } from './25-neak-pean-island.js';
import { FOUR_POOLS } from './25-neak-pean-pools.js';

export const NEAK_PEAN = {
  name: 'Neak Pean',
  theme: 'neakPean',
  score: 'neakPean',
  boss: 'falseNaga',
  shotLook: 'pk',
  knifeLook: 'npKnife',
  reedLook: 'npReed',
  crew: RIVER_CREW,
  reinforcements: ['diver', 'poler', 'oarsman'],
  crates: ['ration', 'sword', 'ration', 'spear', 'ration', 'axe'],
  paintedCrate: 'ed-crate',
  props: [],
  lakeProps: 'neakPean',
  entry: 'bengMealeaDoorOut',
  endWall: 'neakPeanDoor',
  noEntryOverWalls: true,
  leavesFallen: true,
  edgedWords: true,
  zones: [BARAYS_EDGE, THE_GALLOP, DROWNED_CAUSEWAY, FOUR_POOLS, THE_CONDUIT, THE_ISLAND],
};
