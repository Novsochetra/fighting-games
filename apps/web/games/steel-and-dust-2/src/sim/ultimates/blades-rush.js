import { NIGHT_OF_BLADES } from '../../data/ultimates/night-of-blades.js';
import { bodyPoint } from '../fighters/body-point.js';
import { shake } from '../fx/camera-fx.js';
import { climbOver, dropDown, riseWith, SHADOW_AFTER, strikeFromBehind } from './air-lift.js';
import { AIR_AT, AIR_BLOWS, DIVE_AT, HANG_AT, LIFT_AT, RUSH_BLOWS } from './blades-timing.js';
import { blowAt } from './blow-list.js';
import { runBlowList, sparkAt } from './blow-rush.js';
import { hitEveryTarget } from './common.js';
import { keepThemUp, roadUnder } from './keep-up.js';

const { blow: BLOW, rise, airBlow, liftUp, airUp, hangUp } = NIGHT_OF_BLADES;
const { hangTicks, diveTicks } = NIGHT_OF_BLADES;
const RISE_SPARK = { ahead: 16, up: 38 };

function runTwins(game, player, { list, time, move }) {
  const blow = blowAt(list, time);
  if (blow.twin && time === blow.strikeAt + SHADOW_AFTER) {
    strikeFromBehind(game, player, { ...blow, move });
  }
}

export function rush(game, player, time) {
  const run = { list: RUSH_BLOWS, time, move: BLOW };
  runBlowList(game, player, run);
  runTwins(game, player, run);
}

export function lift(game, player, time) {
  if (time === LIFT_AT) {
    hitEveryTarget(game, player, rise);
    sparkAt(game, player, bodyPoint(player, RISE_SPARK));
    shake(game, 3, 10);
  }

  if (time >= LIFT_AT) {
    riseWith(game, player, { along: (time - LIFT_AT + 1) / (AIR_AT - LIFT_AT), up: liftUp });
  }
}

export function cutInAir(game, player, time) {
  keepThemUp(game);
  const run = { list: AIR_BLOWS, time, move: airBlow };
  runBlowList(game, player, run);

  // with nobody to strike, or with a boss, who stays on the road, she keeps to the air all the same
  player.y = Math.min(player.y, roadUnder(game, player) - airUp);
  runTwins(game, player, run);
}

export function climb(game, player, time) {
  keepThemUp(game);
  if (time === HANG_AT) {
    game.io.sfx('warp');
  }

  climbOver(game, player, { along: (time - HANG_AT + 1) / hangTicks, up: hangUp });
}

export function dive(game, player, time) {
  dropDown(game, player, { along: (time - DIVE_AT + 1) / diveTicks });
}
