import { BLUE_CYCLONE } from '../../data/ultimates/blue-cyclone.js';
import { bodyPoint } from '../fighters/body-point.js';
import { shake } from '../fx/camera-fx.js';
import { climbOver, dropDown, riseWith, SHADOW_AFTER, strikeFromBehind } from './air-lift.js';
import { blowAt } from './blow-list.js';
import { runBlowList, sparkAt } from './blow-rush.js';
import { hitEveryTarget } from './common.js';
import { AIR_AT, AIR_BLOWS, DIVE_AT, HANG_AT, LIFT_AT } from './cyclone-timing.js';
import { keepThemUp, roadUnder } from './keep-up.js';

const { rise, airBlow, liftUp, airUp, hangUp, hangTicks, diveTicks } = BLUE_CYCLONE;
const RISE_SPARK = { ahead: 18, up: 36 };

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

export function swingThrough(game, player, time) {
  keepThemUp(game);
  runBlowList(game, player, { list: AIR_BLOWS, time, move: airBlow });

  // with nobody to strike, or with a boss, who stays on the road, he keeps to the air all the same
  player.y = Math.min(player.y, roadUnder(game, player) - airUp);
  const blow = blowAt(AIR_BLOWS, time);
  if (time === blow.strikeAt + SHADOW_AFTER) {
    strikeFromBehind(game, player, { ...blow, move: airBlow });
  }
}

export function climb(game, player, time) {
  keepThemUp(game);

  if (time === HANG_AT) {
    game.io.sfx('warp');
  }

  climbOver(game, player, { along: (time - HANG_AT + 1) / hangTicks, up: hangUp });
}

export function dive(game, player, time) {
  const along = (time - DIVE_AT + 1) / diveTicks;
  dropDown(game, player, { along, sprite: ['chain_slam', 3] });
}
