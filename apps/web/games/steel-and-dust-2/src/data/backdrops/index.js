import { ANGKOR_WAT } from './angkor-wat.js';
import { BAMBOO_PASS } from './bamboo-pass.js';
import { BANTEAY_CHHMAR } from './banteay-chhmar.js';
import { BANTEAY_SREI } from './banteay-srei.js';
import { BANTEAY_SREI_DAWN } from './banteay-srei-dawn.js';
import { BAYON } from './bayon.js';
import { BENG_MEALEA } from './beng-mealea.js';
import { BOKOR } from './bokor.js';
import { EMBER_WOODS } from './ember-woods.js';
import { FIREFLY_HOLLOW } from './firefly-hollow.js';
import { IRON_WORKS } from './iron-works.js';
import { KOH_KER } from './koh-ker.js';
import { KOH_RONG } from './koh-rong.js';
import { MIRAGE_TEMPLE } from './mirage-temple.js';
import { NEAK_PEAN } from './neak-pean.js';
import { OLD_GROVE } from './old-grove.js';
import { PHNOM_DA } from './phnom-da.js';
import { PHNOM_BANAN } from './phnom-banan.js';
import { PHNOM_KULEN } from './phnom-kulen.js';
import { PINE_RIDGE } from './pine-ridge.js';
import { PREAH_KHAN } from './preah-khan.js';
import { PREAH_VIHEAR } from './preah-vihear.js';
import { RAIDER_CAMP } from './raider-camp.js';
import { SAMBOR_PREI_KUK } from './sambor-prei-kuk.js';
import { SANDSTORM_PASS } from './sandstorm-pass.js';
import { TA_PROHM } from './ta-prohm.js';
import { TONLE_SAP } from './tonle-sap.js';
import { WARDEN_FORTRESS } from './warden-fortress.js';

// the painted forests: the layers in assets/backdrops/<folder>/, how fast each one scrolls with
// the camera, and what moves in the air around them; an emitter's x is a spot in its near layer.
// `ground.png` is the road's cross-section, laid along the terrain with row `groundTop` on its
// surface. A forest with hornets' nests names the tree they hang from: the columns `from` to `to`
// of a layer that hold one of its trees, the row `base` where the tree's foot meets its ground,
// the column `bough` where the nest's branch grows from its trunk, and the frame `branch` of
// assets/sprites/fx/nestBranch.png that paints that branch in the tree's bark. A tree with no
// `branch` (a pine, thick with needles) holds the nest by its rope, tied in among its boughs at
// column `bough`
export const PAINTED_BACKDROPS = {
  pineRidge: PINE_RIDGE,
  oldGrove: OLD_GROVE,
  bambooPass: BAMBOO_PASS,
  raiderCamp: RAIDER_CAMP,
  emberWoods: EMBER_WOODS,
  fireflyHollow: FIREFLY_HOLLOW,
  sandstormPass: SANDSTORM_PASS,
  ironWorks: IRON_WORKS,
  wardenFortress: WARDEN_FORTRESS,
  mirageTemple: MIRAGE_TEMPLE,
  angkorWat: ANGKOR_WAT,
  bayon: BAYON,
  tonleSap: TONLE_SAP,
  phnomKulen: PHNOM_KULEN,
  taProhm: TA_PROHM,
  preahVihear: PREAH_VIHEAR,
  kohKer: KOH_KER,
  bokor: BOKOR,
  kohRong: KOH_RONG,
  banteaySrei: BANTEAY_SREI,
  phnomDa: PHNOM_DA,
  samborPreiKuk: SAMBOR_PREI_KUK,
  bengMealea: BENG_MEALEA,
  neakPean: NEAK_PEAN,
  preahKhan: PREAH_KHAN,
  banteayChhmar: BANTEAY_CHHMAR,
  phnomBanan: PHNOM_BANAN,
  banteaySreiDawn: BANTEAY_SREI_DAWN,
};
