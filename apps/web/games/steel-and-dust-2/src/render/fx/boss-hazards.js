import { AP_HAZARD_DRAWERS } from './ap-hazards.js';
import { drawFigRoot, drawGazePillar } from './bayon-hazards.js';
import { FALSE_NAGA_DRAWERS } from './false-naga-hazards.js';
import { drawSpout } from './flood-hazards.js';
import { drawBlaze, drawFlameLance, drawLavaPool, drawSlagPot } from './forge-hazards.js';
import { KRUT_HAZARD_DRAWERS } from './krut-hazards.js';
import {
  drawNagaBolt,
  drawRainbowOrb,
  drawSerpentRise,
  drawSpiritNaga,
  drawTide,
} from './moat-hazards.js';
import {
  drawBamboo,
  drawBoulder,
  drawBrick,
  drawFigFruit,
  drawShard,
  drawSpike,
} from './rock-hazards.js';
import { drawDuskStone, drawDustWave } from './hive-titan-hazards.js';
import { SIEGE_BRUTE_DRAWERS } from './siege-brute-hazards.js';
import { PRISM_HUNTER_DRAWERS } from './prism-hunter-hazards.js';
import { SIGNAL_TYRANT_DRAWERS } from './signal-tyrant-hazards.js';
import { drawDustDevil, drawStormStrike, drawThunderBolt } from './storm-hazards.js';
import { drawCanopic, drawCurseMark, drawMirageBolt, drawScarabs } from './temple-hazards.js';
import { GRAVITY_WARDEN_DRAWERS } from './gravity-warden-hazards.js';
import { PRESSURE_KING_DRAWERS } from './pressure-king-hazards.js';
import { drawGlob, drawPuddle } from './venom-hazards.js';
import { drawChainHook, drawRift } from './warden-hazards.js';
import { drawPerchShadow, drawRoarWave } from './sambor-hazards.js';
import { drawStoneFace } from './stone-face-draw.js';
import { drawWasp } from './wasp-hazards.js';

// how each boss's thrown, fired and laid things are drawn, from the fx/ strips
export const BOSS_HAZARD_DRAWERS = {
  boulder: drawBoulder,
  brick: drawBrick,
  figFruit: drawFigFruit,
  shard: drawShard,
  spike: drawSpike,
  bamboo: drawBamboo,
  glob: drawGlob,
  puddle: drawPuddle,
  wasp: drawWasp,
  thunderBolt: drawThunderBolt,
  dustDevil: drawDustDevil,
  stormStrike: drawStormStrike,
  blaze: drawBlaze,
  slagPot: drawSlagPot,
  lavaPool: drawLavaPool,
  flameLance: drawFlameLance,
  scarabs: drawScarabs,
  canopic: drawCanopic,
  curseMark: drawCurseMark,
  mirageBolt: drawMirageBolt,
  chainHook: drawChainHook,
  rift: drawRift,
  gazePillar: drawGazePillar,
  figRoot: drawFigRoot,
  stoneFace: drawStoneFace,
  tide: drawTide,
  nagaBolt: drawNagaBolt,
  spiritNaga: drawSpiritNaga,
  serpentRise: drawSerpentRise,
  rainbowOrb: drawRainbowOrb,
  spout: drawSpout,
  roarWave: drawRoarWave,
  perchShadow: drawPerchShadow,
  ...AP_HAZARD_DRAWERS,
  ...FALSE_NAGA_DRAWERS,
  ...KRUT_HAZARD_DRAWERS,
  dustWave: drawDustWave,
  duskStone: drawDuskStone,
  ...GRAVITY_WARDEN_DRAWERS,
  ...SIGNAL_TYRANT_DRAWERS,
  ...PRESSURE_KING_DRAWERS,
  ...SIEGE_BRUTE_DRAWERS,
  ...PRISM_HUNTER_DRAWERS,
};
