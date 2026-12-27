import { AP_SCENARIO } from './ap-scenario.js';
import { BANTEAY_SREI_SCENARIO, PHEH_SCENARIO } from './banteay-srei-scenario.js';
import { BENG_MEALEA_SCENARIO } from './beng-mealea-scenario.js';
import { BOKOR_SCENARIO } from './bokor-scenario.js';
import { KOH_KER_SCENARIO } from './koh-ker-scenario.js';
import { KOH_RONG_SCENARIO } from './koh-rong-scenario.js';
import { KULEN_SCENARIO } from './kulen-scenario.js';
import { PHNOM_DA_SCENARIO, YEAK_SCENARIO } from './phnom-da-scenario.js';
import {
  KRUT_SCENARIO,
  PREAH_KHAN_SCENARIO,
  PREAH_KHAN_TEMPLE_SCENARIO,
} from './preah-khan-scenario.js';
import { SAMBOR_PREI_KUK_SCENARIO, SINGHA_SCENARIO } from './sambor-prei-kuk-scenario.js';
import { NEAK_PEAN_SCENARIOS } from './neak-pean-scenario.js';
import { TA_PROHM_SCENARIO } from './ta-prohm-scenario.js';
import { TONLE_SAP_SCENARIO } from './tonle-sap-scenario.js';

export const LATE_SCENARIOS = {
  tonleSap: TONLE_SAP_SCENARIO,
  phnomKulen: KULEN_SCENARIO,
  taProhm: TA_PROHM_SCENARIO,
  kohKer: KOH_KER_SCENARIO,
  bokor: BOKOR_SCENARIO,
  kohRong: KOH_RONG_SCENARIO,
  banteaySrei: BANTEAY_SREI_SCENARIO,
  pheh: PHEH_SCENARIO,
  phnomDa: PHNOM_DA_SCENARIO,
  yeak: YEAK_SCENARIO,
  samborPreiKuk: SAMBOR_PREI_KUK_SCENARIO,
  singha: SINGHA_SCENARIO,
  bengMealea: BENG_MEALEA_SCENARIO,
  ap: AP_SCENARIO,
  ...NEAK_PEAN_SCENARIOS,
  preahKhan: PREAH_KHAN_SCENARIO,
  preahKhanTemple: PREAH_KHAN_TEMPLE_SCENARIO,
  krut: KRUT_SCENARIO,
};
