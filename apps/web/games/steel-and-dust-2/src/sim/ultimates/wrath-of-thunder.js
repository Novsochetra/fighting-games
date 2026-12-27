import { VIEW_WIDTH } from '../../config.js';
import { WRATH_OF_THUNDER } from '../../data/ultimates/wrath-of-thunder.js';
import { shake } from '../fx/camera-fx.js';
import { footingAt } from '../stage/terrain.js';
import { addBurst } from '../summons/bursts.js';
import { endSlowMotion, finishUlt, hitEveryTarget } from './common.js';
import { slamDown, throwDown } from './throw-down.js';
import { dive, hang, lift, rollThrough, spin } from './thunder-air.js';
import { dash, runBlows, startDash } from './thunder-rush.js';
import {
  DARK_AT,
  DIVE_AT,
  HANG_AT,
  RISE_AT,
  ROLL_AT,
  SLAM_AT,
  SPIN_AT,
  thunderFrame,
  WRATH_AT,
} from './thunder-timing.js';
import { openShadowFan } from './ult-shadows.js';

const { dashAt, dashTicks, bolts, staffTip, slam, wrath: WRATH } = WRATH_OF_THUNDER;
const WHITE_TICKS = 4;

// on the road he stands on: a step just ahead of him has its own ground, over his head
const tipOf = ({ x, y, facing }) => ({ x: x + facing * staffTip, y });

// the thunderbolt needs the room, so he comes down facing the middle of the screen
function faceMiddle(game, player) {
  player.facing = player.x < game.camera.x + VIEW_WIDTH / 2 ? 1 : -1;
}

function slamThem(game, player) {
  player.y = footingAt(game.terrain, player.x);
  throwDown(game, () => hitEveryTarget(game, player, slam));
  shake(game, 5, 14);
  game.io.sfx('heavy');
}

function strikeStaff(game, player, time) {
  slamDown(game);

  const index = bolts.indexOf(time - DARK_AT);
  if (index < 0) {
    return;
  }

  const direction = index % 2 ? -1 : 1;
  addBurst(game, { sprite: 'thundermasterBolt', ...tipOf(player), direction, behind: true });
  shake(game, 4, 10);
  game.io.sfx('thunder', false, { x: player.x });
}

function runOverFloor(game, player) {
  addBurst(game, {
    sprite: 'thundermasterFloor',
    ...tipOf(player),
    direction: player.facing,
  });
  throwDown(game, () => hitEveryTarget(game, player, WRATH));
  shake(game, 6, 24);
  game.io.sfx('ultEnd');
}

function whiteOut(game) {
  game.flashTime = WHITE_TICKS;
}

const MOMENTS = {
  1: endSlowMotion,
  [dashAt]: startDash,
  [HANG_AT]: faceMiddle,
  [SLAM_AT]: slamThem,
  [DARK_AT]: whiteOut,
  [WRATH_AT]: runOverFloor,
};

// [until this tick, what he does on each tick of it], in order
const PHASES = [
  [dashAt, (_game, player, time) => openShadowFan(player, time, player.ultFrame)],
  [dashAt + dashTicks, dash],
  [RISE_AT, runBlows],
  [SPIN_AT, lift],
  [ROLL_AT, spin],
  [HANG_AT, rollThrough],
  [DIVE_AT, hang],
  [SLAM_AT, dive],
  [DARK_AT, slamDown],
  [WRATH_AT, strikeStaff],
];

export function runWrathOfThunder(game, player, time) {
  player.ultFrame = thunderFrame(time);
  MOMENTS[time]?.(game, player);
  PHASES.find(([until]) => time < until)?.[1](game, player, time);
  if (time >= WRATH_OF_THUNDER.end) {
    player.blowRush = null;
    finishUlt(player);
  }
}
