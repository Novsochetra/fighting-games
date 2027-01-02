import { COLORS } from '../../art/colors.js';
import { FX_SPRITES } from '../../data/fx-sprites.js';
import { AP_GROUND_MARKS } from './ap-hazards.js';
import { drawDropMark, drawMound } from './ambush-hazards.js';
import { drawBolt, drawBomb, drawFire, drawSand, drawVenom } from './enemy-shots.js';
import { drawPillarMark, drawRootMark } from './bayon-hazards.js';
import { BOSS_HAZARD_DRAWERS } from './boss-hazards.js';
import { drawSpoutMark } from './flood-hazards.js';
import { drawFxFrame } from './fx-sheets.js';
import { FALSE_NAGA_MARKS } from './false-naga-hazards.js';
import { GRAVITY_WARDEN_MARKS } from './gravity-warden-hazards.js';
import { PRESSURE_KING_MARKS } from './pressure-king-hazards.js';
import { drawKnife } from './knife.js';
import { drawRainMark } from './krut-hazards.js';
import { drawReed, drawRisingDiver } from './lurkers.js';
import { drawDuskMark } from './hive-titan-hazards.js';
import { drawLandingShadow, drawRoadMark } from './rock-hazards.js';
import { SIEGE_BRUTE_MARKS } from './siege-brute-hazards.js';
import { PRISM_HUNTER_MARKS } from './prism-hunter-hazards.js';
import { SIGNAL_TYRANT_MARKS } from './signal-tyrant-hazards.js';
import { drawStoneSack } from './stone-sack.js';
import { drawStoneFaceLight } from './stone-face-draw.js';
import { drawStrikeMark } from './storm-hazards.js';
import { drawSmokePot } from './smoke-pot.js';

// the sword's slash wave: a travelling crescent that fades at the end of its flight
function drawSlashWave(painter, wave) {
  const radius = 16;
  const centerX = wave.x - wave.direction * 10;
  painter.alpha(wave.time > 60 ? (70 - wave.time) / 10 : 1);
  for (let i = 0; i <= 16; i++) {
    const angle = -1.2 + (i * 2.4) / 16;
    const x = centerX + Math.cos(angle) * radius * wave.direction;
    const y = wave.y + Math.sin(angle) * radius * 1.2;
    const thickness = i > 3 && i < 13 ? 3 : 2;
    painter.use(wave.color).rect(x - 1, y - 1, thickness + 1, thickness + 1);
    if (i > 2 && i < 14) {
      painter.use(COLORS.white).rect(x - wave.direction * 2, y, 1, 1);
    }
  }

  painter.alpha(1);
}

// a crescent wave loops its strip as it skims the road
function drawCrescent(painter, wave, sheets) {
  const { frames, ticks } = FX_SPRITES.crescent;
  const frame = Math.floor(wave.time / ticks) % frames;
  drawFxFrame(painter, sheets, {
    name: 'crescent',
    frame,
    x: wave.x,
    y: wave.y,
    facing: wave.direction,
  });
}

// the shadow of a pouncer grows and darkens on the spot as he comes down
function drawPounceMark(painter, mark) {
  const left = mark.life - mark.time;
  drawLandingShadow(painter, { x: mark.x, floor: mark.y, y: mark.y - left * 5, time: mark.time });
}

const DRAW_SHOT = {
  smokePot: drawSmokePot,
  knife: drawKnife,
  wave: drawSlashWave,
  bolt: drawBolt,
  sand: drawSand,
  venom: drawVenom,
  bomb: drawBomb,
  fire: drawFire,
  crescent: drawCrescent,
  pounceMark: drawPounceMark,
  dropMark: drawDropMark,
  mound: drawMound,
  lurker: drawReed,
  stoneSack: drawStoneSack,
  ...BOSS_HAZARD_DRAWERS,
};

// what lies flat on the road is drawn under the fighters' feet
const ON_GROUND = new Set([
  'puddle',
  'pounceMark',
  'dropMark',
  'mound',
  'lavaPool',
  'canopic',
  'stoneFace',
  'perchShadow',
  'krutShadow',
  'krutGouge',
  'krutKeepsake',
  'krutFeatherStuck',
]);
// a road's own dust devil (`look`) stands behind whoever it takes, or it would hide him
const isUnder = ({ kind, look }) => ON_GROUND.has(kind) || (kind === 'dustDevil' && Boolean(look));

// what strikes from above has its spot marked on the road under the fighters, and itself over them
const GROUND_MARK = {
  stormStrike: drawStrikeMark,
  serpentRise: drawStrikeMark,
  gazePillar: drawPillarMark,
  figRoot: drawRootMark,
  spout: drawSpoutMark,
  ...FALSE_NAGA_MARKS,
  duskStone: drawDuskMark,
  // under the fighters and the water before the road, which hide what of him is still below
  lurker: drawRisingDiver,
  krutRain: drawRainMark,
  boulder: drawRoadMark,
  ...AP_GROUND_MARKS,
  ...GRAVITY_WARDEN_MARKS,
  ...SIGNAL_TYRANT_MARKS,
  ...PRESSURE_KING_MARKS,
  ...SIEGE_BRUTE_MARKS,
  ...PRISM_HUNTER_MARKS,
};

// the light a thing on the road throws is drawn over the fighters, with what flies
const LIGHT_OVER = { stoneFace: drawStoneFaceLight };

// `road` tells which row a mark or a fire lies on in a column (`surfaceAt`, shot-surface.js)
export function drawProjectiles(painter, projectiles, fxSheets, road) {
  for (const shot of projectiles) {
    if (!isUnder(shot)) {
      DRAW_SHOT[shot.kind](painter, shot, fxSheets, road);
    }

    LIGHT_OVER[shot.kind]?.(painter, shot);
  }
}

// `road` has what a raider waiting overhead is drawn by: what its shadow falls on in each column
// (`floorAt`), the raiders' sheets, the camera, where the hero stands and the road's `backdrop`; and
// `surfaceAt`, as above
export function drawGroundHazards(painter, projectiles, fxSheets, road) {
  for (const shot of projectiles) {
    if (isUnder(shot)) {
      DRAW_SHOT[shot.kind](painter, shot, fxSheets, road);
    }

    GROUND_MARK[shot.kind]?.(painter, shot, fxSheets, road);
  }
}
