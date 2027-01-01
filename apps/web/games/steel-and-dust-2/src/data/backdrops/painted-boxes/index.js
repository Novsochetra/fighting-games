// written by tools/painted_boxes.js
import { TONLE_SAP_BOXES } from './tonle-sap.js';
import { PHNOM_KULEN_BOXES } from './phnom-kulen.js';
import { TA_PROHM_BOXES } from './ta-prohm.js';
import { PREAH_VIHEAR_BOXES } from './preah-vihear.js';
import { KOH_KER_BOXES } from './koh-ker.js';
import { BOKOR_BOXES } from './bokor.js';
import { KOH_RONG_BOXES } from './koh-rong.js';
import { BANTEAY_SREI_BOXES } from './banteay-srei.js';
import { PHNOM_DA_BOXES } from './phnom-da.js';
import { SAMBOR_PREI_KUK_BOXES } from './sambor-prei-kuk.js';
import { BENG_MEALEA_BOXES } from './beng-mealea.js';
import { NEAK_PEAN_BOXES } from './neak-pean.js';
import { PREAH_KHAN_BOXES } from './preah-khan.js';
import { BANTEAY_CHHMAR_BOXES } from './banteay-chhmar.js';
import { PHNOM_BANAN_BOXES } from './phnom-banan.js';
import { BANTEAY_SREI_DAWN_BOXES } from './banteay-srei-dawn.js';

// the painted part of each layer's picture, [x, y, width, height]
export const PAINTED_BOXES = {
  'tonle-sap': TONLE_SAP_BOXES,
  'phnom-kulen': PHNOM_KULEN_BOXES,
  'ta-prohm': TA_PROHM_BOXES,
  'preah-vihear': PREAH_VIHEAR_BOXES,
  'koh-ker': KOH_KER_BOXES,
  bokor: BOKOR_BOXES,
  'koh-rong': KOH_RONG_BOXES,
  'banteay-srei': BANTEAY_SREI_BOXES,
  'phnom-da': PHNOM_DA_BOXES,
  'sambor-prei-kuk': SAMBOR_PREI_KUK_BOXES,
  'beng-mealea': BENG_MEALEA_BOXES,
  'neak-pean': NEAK_PEAN_BOXES,
  'preah-khan': PREAH_KHAN_BOXES,
  'banteay-chhmar': BANTEAY_CHHMAR_BOXES,
  'phnom-banan': PHNOM_BANAN_BOXES,
  'banteay-srei-dawn': BANTEAY_SREI_DAWN_BOXES,
};
