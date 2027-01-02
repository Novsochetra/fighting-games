import { AP_FLIGHTS } from './ap-flights.js';
import { burnBlaze } from './blazes.js';
import { swingHook } from './chain-hook.js';
import { standJar } from './canopic-jars.js';
import { followHero } from './curse-marks.js';
import { flyBoulder } from './boulders.js';
import { flyBrick } from './bricks.js';
import { skimGround } from './crescents.js';
import { flyStone } from './dusk-stones.js';
import { spinDustDevil } from './dust-devils.js';
import { holdDropMark } from './drop-marks.js';
import { flyBomb } from './enemy-shots.js';
import { flyFig } from './fig-fruit.js';
import { growRoot } from './fig-roots.js';
import { runLance } from './flame-lances.js';
import { burnPillar } from './gaze-pillars.js';
import { tunnelMound } from './mounds.js';
import { lieInWait } from './lurkers.js';
import { runWave } from './hive-titan-waves.js';
import { crawlScarabs } from './scarabs.js';
import { coolLava, flySlagPot } from './slag-pots.js';
import { riseSpike } from './spikes.js';
import { glareFace } from './stone-faces.js';
import { crackStrike } from './storm-strikes.js';
import { runThunderBolt } from './thunder-bolts.js';
import { runRift } from './rifts.js';
import { flyGlob, soakPuddle } from './venom-globs.js';
import { flyNagaBolt } from './naga-bolts.js';
import { burstSerpent, sweepSpirit } from './spirit-nagas.js';
import { rollTide } from './tides.js';
import { FALSE_NAGA_FLIGHT } from './false-naga-hazards.js';
import { burstSpout } from './spouts.js';
import { spinOrb } from './rainbow-orb.js';
import { flyBack } from './krut-feather-back.js';
import { fadeGouge, flyFeather, standFeather } from './krut-feathers.js';
import { floatDown } from './krut-keepsake.js';
import { fallRain } from './krut-rain.js';
import { moveShadow } from './krut-shadow.js';
import { fadeMark } from './pounce-mark.js';
import { followHeroBelow } from './perch-shadow.js';
import { runRoarWave } from './roar-waves.js';
import { flySack } from './stone-sack.js';
import { flyWasp } from './wasps.js';
import { flySmokePot } from './smoke-pots.js';
import { GRAVITY_WARDEN_FLIGHT } from './gravity-warden-rules.js';
import { SIEGE_BRUTE_FLIGHT } from './siege-brute-rules.js';
import { PRISM_HUNTER_FLIGHT } from './prism-hunter-rules.js';
import { SIGNAL_TYRANT_FLIGHT } from './signal-tyrant-rules.js';
import { PRESSURE_KING_FLIGHT } from './pressure-king-rules.js';

// shots that fly their own way, and find their own floor, instead of running straight
export const FLIGHT = {
  bomb: flyBomb,
  crescent: skimGround,
  shard: skimGround,
  boulder: flyBoulder,
  brick: flyBrick,
  figFruit: flyFig,
  spike: riseSpike,
  glob: flyGlob,
  puddle: soakPuddle,
  wasp: flyWasp,
  pounceMark: fadeMark,
  thunderBolt: runThunderBolt,
  dustDevil: spinDustDevil,
  stormStrike: crackStrike,
  blaze: burnBlaze,
  slagPot: flySlagPot,
  lavaPool: coolLava,
  flameLance: runLance,
  scarabs: crawlScarabs,
  canopic: standJar,
  curseMark: followHero,
  chainHook: swingHook,
  rift: runRift,
  gazePillar: burnPillar,
  figRoot: growRoot,
  stoneFace: glareFace,
  tide: rollTide,
  nagaBolt: flyNagaBolt,
  spiritNaga: sweepSpirit,
  serpentRise: burstSerpent,
  rainbowOrb: spinOrb,
  dropMark: holdDropMark,
  mound: tunnelMound,
  lurker: lieInWait,
  spout: burstSpout,
  roarWave: runRoarWave,
  perchShadow: followHeroBelow,
  ...AP_FLIGHTS,
  ...FALSE_NAGA_FLIGHT,
  krutFeather: flyFeather,
  krutFeatherStuck: standFeather,
  krutFeatherBack: flyBack,
  krutRain: fallRain,
  krutShadow: moveShadow,
  krutGouge: fadeGouge,
  krutKeepsake: floatDown,
  stoneSack: flySack,
  dustWave: runWave,
  duskStone: flyStone,
  smokePot: flySmokePot,
  ...GRAVITY_WARDEN_FLIGHT,
  ...SIGNAL_TYRANT_FLIGHT,
  ...PRESSURE_KING_FLIGHT,
  ...SIEGE_BRUTE_FLIGHT,
  ...PRISM_HUNTER_FLIGHT,
};
