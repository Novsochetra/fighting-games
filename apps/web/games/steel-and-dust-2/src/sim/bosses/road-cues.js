import { AP_CUES } from './ap-cues.js';
import { BAYON_CUES } from './bayon-cues.js';
import { BEAST_CUES } from './beast-cues.js';
import { HEAP_CUES } from './heap-cues.js';
import { KRUT_CUES } from './krut/cues.js';
import { KULEN_CUES } from './kulen-cues.js';
import { NEAK_PEAN_CUES } from './neak-pean-cues.js';
import { QUARRY_CUES } from './quarry-cues.js';
import { SAMBOR_CUES } from './sambor-cues.js';
import { YEAK_CUES } from './yeak-cues.js';
import { HIVE_TITAN_CUES } from './hive-titan/play.js';
import { WALL_CUES } from '../wall/drum.js';

// read with the first bosses' beats in move-cues.js
export const ROAD_CUES = [
  ...BAYON_CUES,
  ...BEAST_CUES,
  ...KULEN_CUES,
  ...YEAK_CUES,
  ...SAMBOR_CUES,
  ...AP_CUES,
  ...HEAP_CUES,
  ...NEAK_PEAN_CUES,
  ...KRUT_CUES,
  ...HIVE_TITAN_CUES,
  ...WALL_CUES,
  ...QUARRY_CUES,
];
