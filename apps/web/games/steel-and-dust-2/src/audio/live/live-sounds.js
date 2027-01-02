import { hasOwn } from '../../lib/objects.js';
import { AMBUSH_SOUNDS } from './ambush-sounds.js';
import { AP_SOUNDS } from './ap-sounds.js';
import { BALAHA_SOUNDS } from './balaha-sounds.js';
import { BAYON_SOUNDS } from './bayon-sounds.js';
import { BOSS_SOUNDS } from './boss-sounds.js';
import { DUST_SOUNDS } from './dust-sounds.js';
import { ELEMENT_SOUNDS } from './element-sounds.js';
import { EVENT_SOUNDS } from './event-sounds.js';
import { FALSE_NAGA_SOUNDS } from './false-naga-sounds.js';
import { HANDOFF_SOUNDS } from './handoff-sounds.js';
import { HAZARD_SOUNDS } from './hazard-sounds.js';
import { HEAVY_SOUNDS } from './heavy/index.js';
import { LURE_SOUNDS } from './lure-sounds.js';
import { MENU_SOUNDS } from './menu-sounds.js';
import { MOAT_SOUNDS } from './moat-sounds.js';
import { PROW_SOUNDS } from './prow-sounds.js';
import { HIVE_TITAN_SOUNDS } from './hive-titan-sounds.js';
import { PHNOM_BANAN_SOUNDS } from './phnom-banan-sounds.js';
import { SIEGE_BRUTE_SOUNDS } from './siege-brute-sounds.js';
import { PRISM_HUNTER_SOUNDS } from './prism-hunter-sounds.js';
import { SIGNAL_TYRANT_SOUNDS } from './signal-tyrant-sounds.js';
import { PRESSURE_KING_SOUNDS } from './pressure-king-sounds.js';
import { SIGNATURE_SOUNDS } from './signature-sounds.js';
import { SUMMARY_SOUNDS } from './summary-sounds.js';
import { TEMPLE_FIELD_SOUNDS } from './temple-field-sounds.js';
import { TEMPLE_SOUNDS } from './temple-sounds.js';
import { TOPPLE_SOUNDS } from './topple-sounds.js';
import { TRAP_SOUNDS } from './trap-sounds.js';
import { WARDEN_SOUNDS } from './warden-sounds.js';

// the rarer menu, event and boss sounds, built from live nodes each time: { key: (live, start) => {} }
export const LIVE_SOUNDS = {
  ...MENU_SOUNDS,
  ...EVENT_SOUNDS,
  ...FALSE_NAGA_SOUNDS,
  ...HANDOFF_SOUNDS,
  ...SUMMARY_SOUNDS,
  ...SIGNATURE_SOUNDS,
  ...BOSS_SOUNDS,
  ...ELEMENT_SOUNDS,
  ...HEAVY_SOUNDS,
  ...TEMPLE_SOUNDS,
  ...WARDEN_SOUNDS,
  ...BAYON_SOUNDS,
  ...MOAT_SOUNDS,
  ...AMBUSH_SOUNDS,
  ...HAZARD_SOUNDS,
  ...TRAP_SOUNDS,
  ...TOPPLE_SOUNDS,
  ...TEMPLE_FIELD_SOUNDS,
  ...LURE_SOUNDS,
  ...AP_SOUNDS,
  ...BALAHA_SOUNDS,
  ...PROW_SOUNDS,
  ...DUST_SOUNDS,
  ...HIVE_TITAN_SOUNDS,
  ...PHNOM_BANAN_SOUNDS,
  ...SIGNAL_TYRANT_SOUNDS,
  ...PRESSURE_KING_SOUNDS,
  ...SIEGE_BRUTE_SOUNDS,
  ...PRISM_HUNTER_SOUNDS,
};

export function isLiveSound(key) {
  return hasOwn(LIVE_SOUNDS, key);
}
