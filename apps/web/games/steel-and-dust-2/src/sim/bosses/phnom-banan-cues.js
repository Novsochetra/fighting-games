import { GONG_CUES } from './gong-cues.js';
import { GRAVITY_WARDEN_CUES } from './gravity-warden/play.js';
import { HANGER_CUES } from './hanger-cues.js';
import { SMOKE_CUES } from './smoke-cues.js';

// the cues of those who are fought on the road to Phnom Banan, read with the bosses' in move-cues.js
export const PHNOM_BANAN_CUES = [
  ...GONG_CUES,
  ...SMOKE_CUES,
  ...HANGER_CUES,
  ...GRAVITY_WARDEN_CUES,
];
