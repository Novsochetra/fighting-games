import { VIEW_WIDTH } from '../../config.js';
import { BLUE_CYCLONE } from '../../data/ultimates/blue-cyclone.js';
import { shake } from '../fx/camera-fx.js';
import { addBurst } from '../summons/bursts.js';
import { endSlowMotion, finishUlt, hitEveryTarget } from './common.js';
import { climb, dive, lift, swingThrough } from './cyclone-air.js';
import { catchIt, letFly, runBlows, runThrow, windUp } from './cyclone-throw.js';
import {
  AIR_AT,
  BLAST_AT,
  CATCH_AT,
  CYCLONE_AT,
  cycloneFrame,
  DARK_AT,
  CYCLONE_BLOWS,
  DIVE_AT,
  FLY_AT,
  HANG_AT,
  RISE_AT,
  SLAM_AT,
} from './cyclone-timing.js';
import { raiseCyclone, whirlRound } from './cyclone-whirl.js';
import { roadUnder } from './keep-up.js';
import { slamDown, throwDown } from './throw-down.js';
import { openShadowFan } from './ult-shadows.js';

const { throwAt, smash, blast: BLAST } = BLUE_CYCLONE;
const WHITE_TICKS = 4;

function faceMiddle(game, player) {
  player.facing = player.x < game.camera.x + VIEW_WIDTH / 2 ? 1 : -1;
}

function burstUnder(game, player) {
  addBurst(game, { sprite: 'bluetigerBoom', x: player.x, y: player.y, direction: player.facing });
}

function landSmash(game, player) {
  player.y = roadUnder(game, player);
  throwDown(game, () => hitEveryTarget(game, player, smash));
  shake(game, 5, 14);
  game.io.sfx('heavy');
}

function goDark(game) {
  game.flashTime = WHITE_TICKS;
  game.io.sfx('heavyBluetigerCharge');
}

function blowUp(game, player) {
  game.flashTime = WHITE_TICKS;
  burstUnder(game, player);
  hitEveryTarget(game, player, BLAST);
  shake(game, 6, 24);
  game.io.sfx('ultEnd');
}

const MOMENTS = {
  1: endSlowMotion,
  [throwAt]: windUp,
  [FLY_AT]: letFly,
  [CATCH_AT]: catchIt,
  [HANG_AT]: faceMiddle,
  [SLAM_AT]: landSmash,
  [DARK_AT]: goDark,
  [CYCLONE_AT]: raiseCyclone,
  [BLAST_AT]: blowUp,
};

// [until this tick, what he does on each tick of it], in order
const PHASES = [
  [throwAt, (_game, player, time) => openShadowFan(player, time, player.ultFrame)],
  [CYCLONE_BLOWS[0].start, runThrow],
  [RISE_AT, runBlows],
  [AIR_AT, lift],
  [HANG_AT, swingThrough],
  [DIVE_AT, climb],
  [SLAM_AT, dive],
  [CYCLONE_AT, slamDown],
  [BLAST_AT, whirlRound],
];

export function runBlueCyclone(game, player, time) {
  player.ultFrame = cycloneFrame(time);
  MOMENTS[time]?.(game, player);
  PHASES.find(([until]) => time < until)?.[1](game, player, time);
  if (time >= BLUE_CYCLONE.end) {
    player.blowRush = null;
    finishUlt(player);
  }
}
