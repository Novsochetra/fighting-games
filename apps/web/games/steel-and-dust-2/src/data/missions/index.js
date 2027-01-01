import { layoutMission } from './layout.js';
import { PINE_RIDGE } from './specs/01-pine-ridge.js';
import { OLD_GROVE } from './specs/02-old-grove.js';
import { BAMBOO_PASS } from './specs/03-bamboo-pass.js';
import { RAIDER_CAMP } from './specs/04-raider-camp.js';
import { EMBER_WOODS } from './specs/05-ember-woods.js';
import { FIREFLY_HOLLOW } from './specs/06-firefly-hollow.js';
import { SANDSTORM_PASS } from './specs/07-sandstorm-pass.js';
import { IRON_WORKS } from './specs/08-iron-works.js';
import { MIRAGE_TEMPLE } from './specs/09-mirage-temple.js';
import { WARDEN_FORTRESS } from './specs/10-warden-fortress.js';
import { ANGKOR_WAT } from './specs/11-angkor-wat.js';
import { BAYON } from './specs/12-bayon.js';
import { TONLE_SAP } from './specs/13-tonle-sap.js';
import { PHNOM_KULEN } from './specs/14-phnom-kulen.js';
import { TA_PROHM } from './specs/15-ta-prohm.js';
import { PREAH_VIHEAR } from './specs/16-preah-vihear.js';
import { KOH_KER } from './specs/17-koh-ker.js';
import { BOKOR } from './specs/18-bokor.js';
import { KOH_RONG } from './specs/19-koh-rong.js';
import { BANTEAY_SREI } from './specs/20-banteay-srei.js';
import { PHNOM_DA } from './specs/21-phnom-da.js';
import { SAMBOR_PREI_KUK } from './specs/22-sambor-prei-kuk.js';
import { BENG_MEALEA } from './specs/24-beng-mealea.js';
import { NEAK_PEAN } from './specs/25-neak-pean.js';
import { PREAH_KHAN } from './specs/23-preah-khan.js';
import { PHNOM_BANAN } from './specs/26-phnom-banan.js';
import { BANTEAY_CHHMAR } from './specs/27-banteay-chhmar.js';
import { BANTEAY_SREI_DAWN } from './specs/28-banteay-srei-dawn.js';

// the missions as written; the map tour's editor lays an edited copy out again from these
export const MISSION_SPECS = [
  PINE_RIDGE,
  OLD_GROVE,
  BAMBOO_PASS,
  RAIDER_CAMP,
  EMBER_WOODS,
  FIREFLY_HOLLOW,
  SANDSTORM_PASS,
  IRON_WORKS,
  MIRAGE_TEMPLE,
  WARDEN_FORTRESS,
  ANGKOR_WAT,
  BAYON,
  TONLE_SAP,
  PHNOM_KULEN,
  TA_PROHM,
  PREAH_VIHEAR,
  KOH_KER,
  BOKOR,
  KOH_RONG,
  BANTEAY_SREI,
  PHNOM_DA,
  SAMBOR_PREI_KUK,
  BENG_MEALEA,
  NEAK_PEAN,
  PREAH_KHAN,
  BANTEAY_CHHMAR,
  PHNOM_BANAN,
  BANTEAY_SREI_DAWN,
];

export const MISSIONS = MISSION_SPECS.map(layoutMission);

export function missionAt(index) {
  return MISSIONS[index] ?? MISSIONS[0];
}
