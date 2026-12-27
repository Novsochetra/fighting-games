import { BLUE_CYCLONE } from '../../data/ultimates/blue-cyclone.js';
import { bodyPoint } from '../fighters/body-point.js';
import { shake } from '../fx/camera-fx.js';
import { blowAt } from './blow-list.js';
import { runBlowList, sparkAt, strikeOne } from './blow-rush.js';
import { hitEveryTarget } from './common.js';
import { AIR_AT, AIR_BLOWS, DIVE_AT, HANG_AT, LIFT_AT } from './cyclone-timing.js';
import { keepThemUp, roadUnder } from './keep-up.js';
import { leaveUltShadow } from './ult-shadows.js';

const { rise, airBlow, liftUp, airUp, hangUp, hangTicks, diveTicks } = BLUE_CYCLONE;
const RISE_SPARK = { ahead: 18, up: 36 };
// ticks after his own blow at which the shadow on the other side lands its one
const SHADOW_AFTER = 3;

export function lift(game, player, time) {
  if (time === LIFT_AT) {
    hitEveryTarget(game, player, rise);
    sparkAt(game, player, bodyPoint(player, RISE_SPARK));
    shake(game, 3, 10);
  }

  if (time >= LIFT_AT) {
    const along = (time - LIFT_AT + 1) / (AIR_AT - LIFT_AT);
    player.y = roadUnder(game, player) - liftUp * along;
  }
}

function strikeFromBehind(game, player, { sprite, reach }) {
  const { target } = player.blowRush.spot;
  if (!target) {
    return;
  }

  leaveUltShadow(player, {
    sprite,
    x: target.x + player.facing * reach * target.scale,
    facing: -player.facing,
  });
  strikeOne(game, player, { target, move: airBlow });
}

export function swingThrough(game, player, time) {
  keepThemUp(game);
  runBlowList(game, player, { list: AIR_BLOWS, time, move: airBlow });

  // with nobody to strike, or with a boss, who stays on the road, he keeps to the air all the same
  player.y = Math.min(player.y, roadUnder(game, player) - airUp);
  const blow = blowAt(AIR_BLOWS, time);
  if (time === blow.strikeAt + SHADOW_AFTER) {
    strikeFromBehind(game, player, blow);
  }
}

export function climb(game, player, time) {
  keepThemUp(game);

  if (time === HANG_AT) {
    player.blowRush.from = { x: player.x, y: player.y };
    game.io.sfx('warp');
  }

  const { from } = player.blowRush;
  const top = Math.min(from.y, roadUnder(game, player) - hangUp);
  player.y = from.y + (top - from.y) * Math.min(1, ((time - HANG_AT + 1) * 2) / hangTicks);
  player.blowRush.top = player.y;
  leaveUltShadow(player);
}

export function dive(game, player, time) {
  const { top } = player.blowRush;
  const along = (time - DIVE_AT + 1) / diveTicks;
  player.y = top + (roadUnder(game, player) - top) * along;
  leaveUltShadow(player, { sprite: ['chain_slam', 3] });
}
