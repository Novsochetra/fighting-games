import { VIEW_WIDTH } from '../../config.js';
import { NIGHT_OF_BLADES } from '../../data/ultimates/night-of-blades.js';
import { shake } from '../fx/camera-fx.js';
import { climb, cutInAir, dive, lift, rush } from './blades-rush.js';
import { burstOpen, crossSwords, drawIn, openStorm, storm } from './blades-storm.js';
import {
  AIR_AT,
  bladesFrame,
  BLAST_AT,
  DARK_AT,
  DIVE_AT,
  HANG_AT,
  RISE_AT,
  SLAM_AT,
  STEP_AT,
  STORM_AT,
} from './blades-timing.js';
import { startBlowRush } from './blow-rush.js';
import { endSlowMotion, finishUlt, hitEveryTarget } from './common.js';
import { roadUnder } from './keep-up.js';
import { slamDown, throwDown } from './throw-down.js';
import { openShadowFan } from './ult-shadows.js';

const { rushAt, blows, smash, cut: CUT, blast: BLAST } = NIGHT_OF_BLADES;
const WHITE_TICKS = 4;

function drawSwords(game, player) {
  startBlowRush(game, player, { reach: blows[0].reach, spark: 'nightviperBlast' });
  game.io.sfx('heavyNightviperCharge');
}

function faceMiddle(game, player) {
  player.facing = player.x < game.camera.x + VIEW_WIDTH / 2 ? 1 : -1;
}

function landSmash(game, player) {
  player.y = roadUnder(game, player);
  throwDown(game, () => hitEveryTarget(game, player, smash));
  shake(game, 5, 14);
  game.io.sfx('heavy');
}

// the first cut takes them off the road again, up into the storm
function goDark(game, player) {
  game.flashTime = WHITE_TICKS;
  openStorm(game, player);
  hitEveryTarget(game, player, CUT);
  game.io.sfx('heavyNightviperRelease');
}

function throwAll(game, player) {
  game.flashTime = WHITE_TICKS;
  burstOpen(game, player);
  hitEveryTarget(game, player, BLAST);
  shake(game, 6, 24);
  game.io.sfx('ultEnd');
}

const MOMENTS = {
  1: endSlowMotion,
  [rushAt]: drawSwords,
  [HANG_AT]: faceMiddle,
  [SLAM_AT]: landSmash,
  [DARK_AT]: goDark,
  [BLAST_AT]: throwAll,
};

// [until this tick, what she does on each tick of it], in order
const PHASES = [
  [rushAt, (_game, player, time) => openShadowFan(player, time, player.ultFrame)],
  [RISE_AT, rush],
  [AIR_AT, lift],
  [HANG_AT, cutInAir],
  [DIVE_AT, climb],
  [SLAM_AT, dive],
  [DARK_AT, slamDown],
  [STORM_AT, drawIn],
  [STEP_AT, storm],
  [BLAST_AT, crossSwords],
];

export function runNightOfBlades(game, player, time) {
  player.ultFrame = bladesFrame(time);
  MOMENTS[time]?.(game, player);
  PHASES.find(([until]) => time < until)?.[1](game, player, time);
  if (time >= NIGHT_OF_BLADES.end) {
    player.blowRush = null;
    finishUlt(player);
  }
}
