import { AP_KIT } from './ap.js';
import { COBRA_KIT } from './cobra.js';
import { COLOSSUS_KIT } from './colossus.js';
import { DJINN_KIT } from './djinn.js';
import { FALSE_NAGA_KIT } from './false-naga.js';
import { FURNACE_KIT } from './furnace.js';
import { GNOLL_KIT } from './gnoll.js';
import { GRAVITY_WARDEN_KIT } from './gravity-warden.js';
import { GUARDIAN_KIT } from './guardian.js';
import { IRONHORN_KIT } from './ironhorn.js';
import { KHAN_KIT } from './khan.js';
import { KHLA_KIT } from './khla.js';
import { KHLENG_KIT } from './khleng.js';
import { KRUT_KIT } from './krut.js';
import { OX_KIT } from './ox.js';
import { NAGA_KIT } from './naga.js';
import { PHARAOH_KIT } from './pharaoh.js';
import { PHEH_KIT } from './pheh.js';
import { PRESSURE_KING_KIT } from './pressure-king.js';
import { QUEEN_KIT } from './queen.js';
import { HIVE_TITAN_KIT } from './hive-titan.js';
import { SIEGE_BRUTE_KIT } from './siege-brute.js';
import { SIGNAL_TYRANT_KIT } from './signal-tyrant.js';
import { SINGHA_KIT, SINGHA_MOSS_KIT } from './singha.js';
import { YEAK_KIT } from './yeak.js';
import { YUTTHKA_KIT } from './yutthka.js';

// each boss with a kit of its own skills and ultimate; a boss without one swipes, slams and charges
export const BOSS_KITS = {
  khan: KHAN_KIT,
  colossus: COLOSSUS_KIT,
  ironhorn: IRONHORN_KIT,
  cobra: COBRA_KIT,
  queen: QUEEN_KIT,
  gnoll: GNOLL_KIT,
  djinn: DJINN_KIT,
  furnace: FURNACE_KIT,
  pharaoh: PHARAOH_KIT,
  brute: OX_KIT,
  guardian: GUARDIAN_KIT,
  naga: NAGA_KIT,
  khla: KHLA_KIT,
  khleng: KHLENG_KIT,
  // Me Thmor fights with the Rust Colossus's kit until his own moves are made
  thmor: COLOSSUS_KIT,
  // the Lamplighter fights with the Storm Djinn's kit until his own moves are made
  lamplighter: DJINN_KIT,
  yutthka: YUTTHKA_KIT,
  pheh: PHEH_KIT,
  yeak: YEAK_KIT,
  singha: SINGHA_KIT,
  singhaMoss: SINGHA_MOSS_KIT,
  ap: AP_KIT,
  falseNaga: FALSE_NAGA_KIT,
  krut: KRUT_KIT,
  hiveTitan: HIVE_TITAN_KIT,
  warden: GRAVITY_WARDEN_KIT,
  tyrant: SIGNAL_TYRANT_KIT,
  pressureKing: PRESSURE_KING_KIT,
  siegeBrute: SIEGE_BRUTE_KIT,
};
