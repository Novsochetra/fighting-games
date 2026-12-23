import { lastOf } from '../../../lib/lists.js';
import { CAUSEWAY_GROUND, riseAt } from './24-beng-mealea-causeway-stones.js';

// the gong's picture begins over the bay's floor and stands on the stage past it
const GONG = { x: 958, column: 59 };
const STAGE = lastOf(CAUSEWAY_GROUND)[1] - riseAt(GONG.column);

// the raiders' camp on the last length of the causeway: breakfast on the fire at the end of the quay, nothing near it,
// and a lamp on the beam of their deck over the open bay
export const CAMP_DRESS = [
  [794, 'moat-hearth'],
  [852, 'moat-lamp-bay', 26],
];

// whoever wants the raft strikes the gong, which hangs over open water with nothing beside it; the raft's
// rope goes out from the gong's own post
export const STAGE_DRESS = [
  [GONG.x, 'moat-gong-stand', STAGE],
  [1008, 'moat-kingfisher', 96],
];
