import { NEAK_PEAN_CAUSEWAY_DRESS } from './neak-pean-dress-causeway.js';
import { NEAK_PEAN_CONDUIT_DRESS } from './neak-pean-dress-conduit.js';
import { NEAK_PEAN_EDGE_DRESS } from './neak-pean-dress-edge.js';
import { NEAK_PEAN_GALLOP_DRESS } from './neak-pean-dress-gallop.js';
import { NEAK_PEAN_ISLAND_STONE } from './neak-pean-dress-island.js';
import { NEAK_PEAN_POOLS_DRESS } from './neak-pean-dress-pools.js';
import { NEAK_PEAN_SUNK_DRESS } from './neak-pean-dress-sunk.js';
import { NP_HOIST_DRESS } from './neak-pean-hoist.js';
import { NP_WELL_DRESS } from './neak-pean-well.js';

export const NEAK_PEAN_DRESS = {
  ...NEAK_PEAN_EDGE_DRESS,
  ...NEAK_PEAN_GALLOP_DRESS,
  ...NEAK_PEAN_CAUSEWAY_DRESS,
  ...NEAK_PEAN_POOLS_DRESS,
  ...NEAK_PEAN_CONDUIT_DRESS,
  ...NEAK_PEAN_ISLAND_STONE,
  ...NEAK_PEAN_SUNK_DRESS,
  ...NP_HOIST_DRESS,
  ...NP_WELL_DRESS,
};
