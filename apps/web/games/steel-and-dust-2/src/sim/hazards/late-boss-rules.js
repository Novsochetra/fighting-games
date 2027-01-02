import { FALSE_NAGA_RULES } from './false-naga-hazards.js';
import { HIVE_TITAN_RULES } from './hive-titan-rules.js';
import { KRUT_RULES } from './krut-rules.js';
import { GRAVITY_WARDEN_RULES } from './gravity-warden-rules.js';
import { SIEGE_BRUTE_RULES } from './siege-brute-rules.js';
import { PRISM_HUNTER_RULES } from './prism-hunter-rules.js';
import { SIGNAL_TYRANT_RULES } from './signal-tyrant-rules.js';
import { PRESSURE_KING_RULES } from './pressure-king-rules.js';

// what the bosses who came last send at a hero, each with a file of his own
export const LATE_BOSS_RULES = {
  ...FALSE_NAGA_RULES,
  ...KRUT_RULES,
  ...HIVE_TITAN_RULES,
  ...GRAVITY_WARDEN_RULES,
  ...SIGNAL_TYRANT_RULES,
  ...PRESSURE_KING_RULES,
  ...SIEGE_BRUTE_RULES,
  ...PRISM_HUNTER_RULES,
};
