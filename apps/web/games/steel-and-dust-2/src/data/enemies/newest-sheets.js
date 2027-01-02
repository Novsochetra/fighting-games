import { BANTEAY_CHHMAR_SHEETS } from './banteay-chhmar-sheets.js';
import { BANTEAY_SREI_DAWN_SHEETS } from './banteay-srei-dawn-sheets.js';
import { NEAK_PEAN_SHEETS } from './neak-pean-sheets.js';
import { PHNOM_BANAN_SHEETS } from './phnom-banan-sheets.js';
import { PHNOM_KULEN_SHEETS } from './phnom-kulen-sheets.js';
import { PREAH_KHAN_SHEETS } from './preah-khan-sheets.js';
import { PRESSURE_KING_SHEETS } from './pressure-king-sheets.js';
import { TA_PROHM_SHEETS } from './ta-prohm-sheets.js';

export const NEWEST_SHEETS = {
  ...NEAK_PEAN_SHEETS,
  ...PREAH_KHAN_SHEETS,
  ...BANTEAY_CHHMAR_SHEETS,
  ...PHNOM_BANAN_SHEETS,
  ...BANTEAY_SREI_DAWN_SHEETS,
  ...PRESSURE_KING_SHEETS,
  ...TA_PROHM_SHEETS,
  ...PHNOM_KULEN_SHEETS,
};
