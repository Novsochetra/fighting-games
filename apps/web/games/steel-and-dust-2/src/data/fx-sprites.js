import { LATE_BOSS_FX_SPRITES } from './late-boss-fx-sprites.js';
import { RENDER_SCALE } from '../config.js';
import { FACE_FX_SPRITES } from './face-fx-sprites.js';
import { ROAD_SHOT_FX_SPRITES } from './fx-sprites-road-shots.js';
import { STEP_FX_SPRITES } from './fx-sprites-steps.js';
import { HEAVY_FX_SPRITES } from './heavy-fx-sprites/index.js';
import { TOPPLE_FX_SPRITES } from './topple-fx-sprites.js';

// PixelLab effect strips in assets/sprites/fx/: one row of frames, drawn at the hero sprites'
// resolution; anchor = the pixel that sits on the effect's point (ground or centre)
export const FX_SPRITES = {
  // the Smoke Carrier's pot turning over in the air, at his own sheet's size
  smokePot: { frameWidth: 40, frameHeight: 40, frames: 8, ticks: 3, anchorX: 20, anchorY: 20 },
  thorns: { frameWidth: 93, frameHeight: 131, frames: 14, ticks: 3, anchorX: 45, anchorY: 100 },
  ice: { frameWidth: 70, frameHeight: 99, frames: 14, ticks: 3, anchorX: 39, anchorY: 88 },
  stag: { frameWidth: 96, frameHeight: 80, frames: 8, ticks: 4, anchorX: 47, anchorY: 75 },
  nova: { frameWidth: 144, frameHeight: 165, frames: 16, ticks: 3, anchorX: 72, anchorY: 56 },
  shatter: { frameWidth: 113, frameHeight: 136, frames: 10, ticks: 3, anchorX: 55, anchorY: 49 },
  firefly: { frameWidth: 20, frameHeight: 20, frames: 6, ticks: 4, anchorX: 10, anchorY: 10 },
  pillar: { frameWidth: 81, frameHeight: 111, frames: 12, ticks: 3, anchorX: 42, anchorY: 95 },
  burn: { frameWidth: 48, frameHeight: 64, frames: 8, ticks: 4, anchorX: 24, anchorY: 60 },
  inferno: { frameWidth: 244, frameHeight: 180, frames: 16, ticks: 3, anchorX: 122, anchorY: 131 },
  phoenix: { frameWidth: 128, frameHeight: 96, frames: 6, ticks: 4, anchorX: 64, anchorY: 52 },
  lion: { frameWidth: 216, frameHeight: 155, frames: 6, ticks: 4, anchorX: 108, anchorY: 151 },
  feathers: { frameWidth: 66, frameHeight: 70, frames: 8, ticks: 2, anchorX: 18, anchorY: 23 },
  crescent: { frameWidth: 96, frameHeight: 64, frames: 6, ticks: 3, anchorX: 88, anchorY: 62 },
  boulder: { frameWidth: 56, frameHeight: 56, frames: 4, ticks: 4, anchorX: 28, anchorY: 28 },
  shards: { frameWidth: 64, frameHeight: 64, frames: 6, ticks: 4, anchorX: 32, anchorY: 63 },
  // the Colossus's boulder and its burst, turned to the Boulder Thrower's grey stone
  stoneBoulder: { frameWidth: 56, frameHeight: 56, frames: 4, ticks: 4, anchorX: 28, anchorY: 28 },
  stoneShards: { frameWidth: 64, frameHeight: 64, frames: 6, ticks: 4, anchorX: 32, anchorY: 63 },
  brick: { frameWidth: 20, frameHeight: 20, frames: 4, ticks: 3, anchorX: 10, anchorY: 10 },
  brickShards: { frameWidth: 56, frameHeight: 36, frames: 6, ticks: 3, anchorX: 28, anchorY: 35 },
  figFruit: { frameWidth: 16, frameHeight: 16, frames: 4, ticks: 4, anchorX: 8, anchorY: 8 },
  figPulp: { frameWidth: 48, frameHeight: 28, frames: 6, ticks: 3, anchorX: 24, anchorY: 27 },
  spike: { frameWidth: 64, frameHeight: 96, frames: 8, ticks: 4, anchorX: 32, anchorY: 95 },
  bamboo: { frameWidth: 160, frameHeight: 168, frames: 4, ticks: 6, anchorX: 40, anchorY: 166 },
  stars: { frameWidth: 56, frameHeight: 32, frames: 4, ticks: 4, anchorX: 28, anchorY: 16 },
  impact: { frameWidth: 104, frameHeight: 104, frames: 6, ticks: 3, anchorX: 52, anchorY: 102 },
  glob: { frameWidth: 44, frameHeight: 20, frames: 4, ticks: 4, anchorX: 35, anchorY: 10 },
  puddle: { frameWidth: 80, frameHeight: 40, frames: 6, ticks: 6, anchorX: 40, anchorY: 38 },
  hypnosis: { frameWidth: 128, frameHeight: 80, frames: 8, ticks: 3, anchorX: 64, anchorY: 40 },
  wasp: { frameWidth: 56, frameHeight: 48, frames: 4, ticks: 3, anchorX: 28, anchorY: 24 },
  eruption: { frameWidth: 144, frameHeight: 144, frames: 6, ticks: 3, anchorX: 72, anchorY: 143 },
  mound: { frameWidth: 96, frameHeight: 58, frames: 4, ticks: 5, anchorX: 52, anchorY: 56 },
  howl: { frameWidth: 112, frameHeight: 112, frames: 6, ticks: 3, anchorX: 56, anchorY: 56 },
  lionHowl: { frameWidth: 112, frameHeight: 112, frames: 6, ticks: 3, anchorX: 56, anchorY: 56 },
  bones: { frameWidth: 144, frameHeight: 72, frames: 6, ticks: 3, anchorX: 72, anchorY: 71 },
  redeye: { frameWidth: 56, frameHeight: 16, frames: 4, ticks: 3, anchorX: 15, anchorY: 8 },
  zap: { frameWidth: 120, frameHeight: 56, frames: 4, ticks: 3, anchorX: 114, anchorY: 28 },
  tornado: { frameWidth: 136, frameHeight: 160, frames: 8, ticks: 4, anchorX: 68, anchorY: 158 },
  thunder: { frameWidth: 232, frameHeight: 352, frames: 8, ticks: 3, anchorX: 116, anchorY: 348 },
  blaze: { frameWidth: 80, frameHeight: 64, frames: 6, ticks: 5, anchorX: 40, anchorY: 62 },
  slag: { frameWidth: 96, frameHeight: 64, frames: 4, ticks: 4, anchorX: 48, anchorY: 32 },
  lava: { frameWidth: 112, frameHeight: 72, frames: 6, ticks: 4, anchorX: 56, anchorY: 70 },
  beam: { frameWidth: 160, frameHeight: 72, frames: 4, ticks: 3, anchorX: 154, anchorY: 36 },
  flare: { frameWidth: 128, frameHeight: 96, frames: 4, ticks: 3, anchorX: 16, anchorY: 48 },
  steam: { frameWidth: 80, frameHeight: 128, frames: 6, ticks: 4, anchorX: 40, anchorY: 126 },
  gazePillar: { frameWidth: 104, frameHeight: 210, frames: 8, ticks: 4, anchorX: 52, anchorY: 204 },
  figRoot: { frameWidth: 96, frameHeight: 104, frames: 8, ticks: 4, anchorX: 48, anchorY: 98 },
  // the same in the bark of the fig on the Lion Terrace, only its tip alight (sp_zone_terrace_root.py)
  spLionRoot: { frameWidth: 96, frameHeight: 104, frames: 8, ticks: 4, anchorX: 48, anchorY: 98 },
  // the pale fig root of Sambor Prei Kuk's floor (sp_zone_fig_root.py), struck as `figRoot` is,
  // the paving heaving over it first instead of a crack of light
  spRootStrike: {
    frameWidth: 56,
    frameHeight: 104,
    frames: 8,
    ticks: 4,
    anchorX: 28,
    anchorY: 100,
    tell: 'heave',
  },
  rockBurst: { frameWidth: 104, frameHeight: 140, frames: 8, ticks: 4, anchorX: 52, anchorY: 134 },
  stoneFace: { frameWidth: 144, frameHeight: 216, frames: 8, ticks: 8, anchorX: 72, anchorY: 206 },
  scarab: { frameWidth: 48, frameHeight: 24, frames: 4, ticks: 3, anchorX: 24, anchorY: 19 },
  canopic: { frameWidth: 80, frameHeight: 64, frames: 6, ticks: 4, anchorX: 40, anchorY: 59 },
  curse: { frameWidth: 48, frameHeight: 48, frames: 4, ticks: 6, anchorX: 24, anchorY: 24 },
  sunfall: { frameWidth: 96, frameHeight: 160, frames: 6, ticks: 4, anchorX: 48, anchorY: 156 },
  mirageBolt: { frameWidth: 48, frameHeight: 24, frames: 4, ticks: 3, anchorX: 37, anchorY: 12 },
  tide: { frameWidth: 95, frameHeight: 99, frames: 8, ticks: 4, anchorX: 42, anchorY: 96 },
  splash: { frameWidth: 78, frameHeight: 99, frames: 7, ticks: 3, anchorX: 39, anchorY: 96 },
  // the reed a diver breathes through, in three makes, each quiet (0-3) and with his bubbles (4-7),
  // and the fish he startles, a game pixel to each of theirs (scale 2)
  reedTell: { frameWidth: 40, frameHeight: 28, frames: 24, ticks: 9, anchorX: 20, anchorY: 21 },
  reedFish: { frameWidth: 56, frameHeight: 40, frames: 9, ticks: 3, anchorX: 10, anchorY: 35 },
  // the same splash out of a flood's ochre silt
  siltSplash: { frameWidth: 78, frameHeight: 99, frames: 7, ticks: 3, anchorX: 39, anchorY: 96 },
  // the same in Sambor Prei Kuk's green seep water (sp_zone_fig_fx.py), thrown up by what falls in it
  spSplash: { frameWidth: 78, frameHeight: 99, frames: 7, ticks: 3, anchorX: 39, anchorY: 96 },
  // and in the teal of its old moat (sp_zone_raft_spray.py)
  spMoatSplash: { frameWidth: 78, frameHeight: 99, frames: 7, ticks: 3, anchorX: 39, anchorY: 96 },
  bmSplash: { frameWidth: 98, frameHeight: 72, frames: 8, ticks: 3, anchorX: 48, anchorY: 69 },
  // and out of the clear jade of Neak Pean's lake
  jadeSplash: { frameWidth: 124, frameHeight: 80, frames: 7, ticks: 3, anchorX: 62, anchorY: 76 },
  serpentRise: {
    frameWidth: 192,
    frameHeight: 195,
    frames: 8,
    ticks: 4,
    anchorX: 81,
    anchorY: 192,
  },
  spiritNaga: { frameWidth: 134, frameHeight: 108, frames: 7, ticks: 4, anchorX: 91, anchorY: 43 },
  rainbowOrb: { frameWidth: 104, frameHeight: 104, frames: 8, ticks: 4, anchorX: 52, anchorY: 52 },
  nagaBolt: { frameWidth: 65, frameHeight: 53, frames: 4, ticks: 3, anchorX: 44, anchorY: 21 },
  // the Yeak's water, light and stone, a game pixel to each of theirs (scale 2)
  floodSplash: { frameWidth: 112, frameHeight: 60, frames: 8, ticks: 4, anchorX: 56, anchorY: 58 },
  floodSpout: { frameWidth: 64, frameHeight: 78, frames: 10, ticks: 4, anchorX: 32, anchorY: 76 },
  floodBoil: { frameWidth: 44, frameHeight: 18, frames: 6, ticks: 5, anchorX: 22, anchorY: 16 },
  floodDrift: { frameWidth: 76, frameHeight: 40, frames: 3, ticks: 1, anchorX: 38, anchorY: 36 },
  yeakSweep: { frameWidth: 244, frameHeight: 56, frames: 4, ticks: 3, anchorX: 106, anchorY: 26 },
  yeakSlam: { frameWidth: 136, frameHeight: 110, frames: 4, ticks: 3, anchorX: 24, anchorY: 96 },
  laterite: { frameWidth: 48, frameHeight: 48, frames: 8, ticks: 6, anchorX: 24, anchorY: 46 },
  glint: { frameWidth: 32, frameHeight: 32, frames: 4, ticks: 4, anchorX: 16, anchorY: 16 },
  parry: { frameWidth: 96, frameHeight: 96, frames: 4, ticks: 3, anchorX: 48, anchorY: 48 },
  axeWhirl: { frameWidth: 176, frameHeight: 144, frames: 6, ticks: 3, anchorX: 88, anchorY: 72 },
  hook: { frameWidth: 56, frameHeight: 32, frames: 1, ticks: 1, anchorX: 3, anchorY: 21 },
  chain: { frameWidth: 48, frameHeight: 12, frames: 1, ticks: 1, anchorX: 0, anchorY: 6 },
  // the Rope Hauler's hook on its rope, drawn as the Warden Ox's on its chain
  grapple: { frameWidth: 24, frameHeight: 20, frames: 1, ticks: 1, anchorX: 3, anchorY: 9 },
  rope: { frameWidth: 48, frameHeight: 12, frames: 1, ticks: 1, anchorX: 0, anchorY: 6 },
  pounce: { frameWidth: 202, frameHeight: 127, frames: 8, ticks: 3, anchorX: 101, anchorY: 99 },
  strike: { frameWidth: 67, frameHeight: 53, frames: 7, ticks: 2, anchorX: 33, anchorY: 27 },
  awaken: { frameWidth: 60, frameHeight: 100, frames: 10, ticks: 3, anchorX: 30, anchorY: 86 },
  gather: { frameWidth: 67, frameHeight: 84, frames: 8, ticks: 2, anchorX: 33, anchorY: 76 },
  sever: { frameWidth: 55, frameHeight: 55, frames: 7, ticks: 2, anchorX: 24, anchorY: 27 },
  keg: { frameWidth: 39, frameHeight: 62, frames: 3, ticks: 1, anchorX: 20, anchorY: 61 },
  // Phnom Banan's: the same without its sign
  pbKeg: { frameWidth: 39, frameHeight: 62, frames: 3, ticks: 1, anchorX: 20, anchorY: 61 },
  // Preah Khan's, two of its pixels to each side of a pixel of the scene, a burnt band in place of the sign; it
  // stands on a coping, not down in the grass
  pkKeg: { frameWidth: 60, frameHeight: 72, frames: 3, ticks: 1, anchorX: 30, anchorY: 80 },
  blast: { frameWidth: 79, frameHeight: 69, frames: 8, ticks: 4, anchorX: 40, anchorY: 68 },
  hammerHead: { frameWidth: 101, frameHeight: 85, frames: 1, ticks: 1, anchorX: 50, anchorY: 84 },
  hammerPipe: { frameWidth: 53, frameHeight: 143, frames: 1, ticks: 1, anchorX: 26, anchorY: 143 },
  hornetNest: { frameWidth: 89, frameHeight: 72, frames: 3, ticks: 1, anchorX: 43, anchorY: 71 },
  nestBranch: { frameWidth: 89, frameHeight: 72, frames: 4, ticks: 1, anchorX: 43, anchorY: 71 },
  hornet: { frameWidth: 49, frameHeight: 39, frames: 4, ticks: 2, anchorX: 26, anchorY: 26 },
  quicksand: { frameWidth: 60, frameHeight: 20, frames: 6, ticks: 6, anchorX: 30, anchorY: 7 },
  slagVent: { frameWidth: 46, frameHeight: 119, frames: 10, ticks: 4, anchorX: 23, anchorY: 106 },
  conveyor: { frameWidth: 80, frameHeight: 48, frames: 6, ticks: 1, anchorX: 41, anchorY: 47 },
  furnaceMouth: { frameWidth: 82, frameHeight: 75, frames: 4, ticks: 5, anchorX: 42, anchorY: 74 },
  spikeTrap: { frameWidth: 78, frameHeight: 58, frames: 20, ticks: 1, anchorX: 39, anchorY: 32 },
  templeBoulder: { frameWidth: 94, frameHeight: 91, frames: 4, ticks: 3, anchorX: 47, anchorY: 90 },
  crackedFloor: { frameWidth: 102, frameHeight: 58, frames: 4, ticks: 1, anchorX: 51, anchorY: 16 },
  faceTower: { frameWidth: 92, frameHeight: 128, frames: 4, ticks: 1, anchorX: 45, anchorY: 127 },
  campfire: { frameWidth: 52, frameHeight: 96, frames: 6, ticks: 5, anchorX: 26, anchorY: 95 },
  deadTree: { frameWidth: 169, frameHeight: 117, frames: 4, ticks: 1, anchorX: 38, anchorY: 116 },
  ...TOPPLE_FX_SPRITES,
  ...HEAVY_FX_SPRITES,
  ...ROAD_SHOT_FX_SPRITES,
  ...STEP_FX_SPRITES,
  ...FACE_FX_SPRITES,
  ...LATE_BOSS_FX_SPRITES,
};

export const FX_SCALE = 1 / RENDER_SCALE;

// the scale of a strip painted at a pixel to a world pixel
export const WORLD_SIZE = RENDER_SCALE;

// ticks an effect takes to play through once
export function fxLength(name) {
  const sprite = FX_SPRITES[name];

  return sprite.frames * sprite.ticks;
}

// a rock of another look (the Boulder Thrower's grey stone) has sheets of its own, named for it
export function sheetOf(rock, name) {
  return rock.look ? `${rock.look}${name[0].toUpperCase()}${name.slice(1)}` : name;
}

// how big such a rock's sheet is drawn: a `whole` one always at its own size
export const rockScale = (rock, name) => (FX_SPRITES[sheetOf(rock, name)].whole ? 1 : rock.size);
