import { GONG_BEARER } from './types/gong-bearer.js';
import { HANGER_RAIDERS } from './types/hanger-raider.js';
import { SMOKE_CARRIER } from './types/smoke-carrier.js';

// the raiders who mine the bats' cave under Phnom Banan
export const CAVE_RAIDERS = {
  ...HANGER_RAIDERS,
  ...SMOKE_CARRIER,
  ...GONG_BEARER,
};
