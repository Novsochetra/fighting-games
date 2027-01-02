// written by tools/pack_enemy_sheets.py: run it again after adding an enemy sheet
import { PIECES as ap } from './ap.js';
import { PIECES as assassin } from './assassin.js';
import { PIECES as boarders } from './boarders.js';
import { PIECES as bomber } from './bomber.js';
import { PIECES as bulwark } from './bulwark.js';
import { PIECES as cobra } from './cobra.js';
import { PIECES as colossus } from './colossus.js';
import { PIECES as crater } from './crater.js';
import { PIECES as craterBare } from './craterBare.js';
import { PIECES as craterCracked } from './craterCracked.js';
import { PIECES as craterSplit } from './craterSplit.js';
import { PIECES as cutter } from './cutter.js';
import { PIECES as diver } from './diver.js';
import { PIECES as djinn } from './djinn.js';
import { PIECES as falseNaga } from './falseNaga.js';
import { PIECES as furnace } from './furnace.js';
import { PIECES as ghoul } from './ghoul.js';
import { PIECES as gongman } from './gongman.js';
import { PIECES as gnoll } from './gnoll.js';
import { PIECES as guardian } from './guardian.js';
import { PIECES as hauler } from './hauler.js';
import { PIECES as hodman } from './hodman.js';
import { PIECES as hanger } from './hanger.js';
import { PIECES as hound } from './hound.js';
import { PIECES as ironhorn } from './ironhorn.js';
import { PIECES as jackal } from './jackal.js';
import { PIECES as juggernaut } from './juggernaut.js';
import { PIECES as khan } from './khan.js';
import { PIECES as khla } from './khla.js';
import { PIECES as krut } from './krut.js';
import { PIECES as macaque } from './macaque.js';
import { PIECES as monk } from './monk.js';
import { PIECES as naga } from './naga.js';
import { PIECES as oarsman } from './oarsman.js';
import { PIECES as ox } from './ox.js';
import { PIECES as pharaoh } from './pharaoh.js';
import { PIECES as poler } from './poler.js';
import { PIECES as pressureKing } from './pressureKing.js';
import { PIECES as prow } from './prow.js';
import { PIECES as queen } from './queen.js';
import { PIECES as raider } from './raider.js';
import { PIECES as hiveTitan } from './hiveTitan.js';
import { PIECES as roller } from './roller.js';
import { PIECES as sawyer } from './sawyer.js';
import { PIECES as scavenger } from './scavenger.js';
import { PIECES as scorpion } from './scorpion.js';
import { PIECES as sentry } from './sentry.js';
import { PIECES as shorer } from './shorer.js';
import { PIECES as singha } from './singha.js';
import { PIECES as singhaMoss } from './singhaMoss.js';
import { PIECES as slinger } from './slinger.js';
import { PIECES as smoker } from './smoker.js';
import { PIECES as spitter } from './spitter.js';
import { PIECES as stoker } from './stoker.js';
import { PIECES as stonedrum } from './stonedrum.js';
import { PIECES as stoneshield } from './stoneshield.js';
import { PIECES as stonespear } from './stonespear.js';
import { PIECES as tombguard } from './tombguard.js';
import { PIECES as siegeBrute } from './siegeBrute.js';
import { PIECES as tyrant } from './tyrant.js';
import { PIECES as vineman } from './vineman.js';
import { PIECES as vulture } from './vulture.js';
import { PIECES as warden } from './warden.js';
import { PIECES as witch } from './witch.js';
import { PIECES as yeak } from './yeak.js';

export const ENEMY_ATLAS = {
  ap,
  assassin,
  boarders,
  bomber,
  bulwark,
  cobra,
  colossus,
  crater,
  craterBare,
  craterCracked,
  craterSplit,
  cutter,
  diver,
  djinn,
  // the greyed copy keeps the Storm Djinn's frame layout
  djinnFog: djinn,
  // the Ash King's recoloured copy keeps Gravel Khan's frame layout, his raiders' theirs
  khanAsh: khan,
  lurker: assassin,
  firepot: bomber,
  mantlet: bulwark,
  breaker: ox,
  falseNaga,
  furnace,
  ghoul,
  gongman,
  gnoll,
  guardian,
  hauler,
  hodman,
  hanger,
  hound,
  ironhorn,
  jackal,
  juggernaut,
  khan,
  khla,
  krut,
  macaque,
  monk,
  naga,
  oarsman,
  ox,
  pharaoh,
  poler,
  pressureKing,
  prow,
  queen,
  raider,
  hiveTitan,
  roller,
  sawyer,
  scavenger,
  scorpion,
  sentry,
  shorer,
  singha,
  singhaMoss,
  slinger,
  smoker,
  spitter,
  stoker,
  stonedrum,
  stoneshield,
  stonespear,
  tombguard,
  siegeBrute,
  tyrant,
  vineman,
  vulture,
  warden,
  witch,
  yeak,
};
