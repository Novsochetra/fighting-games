import { GROUND_Y } from '../../../config.js';
import { MOAT_LEVEL } from '../moats.js';

// how deep an air moat is carved below the road (moats.js: 120 under the water's level)
const AIR_BED = MOAT_LEVEL + 120 - GROUND_Y;

// a deck over an air moat measures its rise from the moat's bed; this is the rise that puts it
// `rise` above the road
export const overAir = (rise) => AIR_BED + rise;
