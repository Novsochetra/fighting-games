import { roadUnder } from './keep-up.js';
import { strikeOne } from './blow-rush.js';
import { leaveUltShadow } from './ult-shadows.js';

// ticks after a hero's own blow at which the shadow on the other side lands its one
export const SHADOW_AFTER = 3;

export function riseWith(game, player, { along, up }) {
  player.y = roadUnder(game, player) - up * along;
}

export function strikeFromBehind(game, player, { sprite, reach, move }) {
  const { target } = player.blowRush.spot;
  if (!target) {
    return;
  }

  leaveUltShadow(player, {
    sprite,
    x: target.x + player.facing * reach * target.scale,
    facing: -player.facing,
  });
  strikeOne(game, player, { target, move });
}

export function climbOver(game, player, { along, up }) {
  const { blowRush } = player;
  blowRush.climbFrom ??= player.y;

  const top = Math.min(blowRush.climbFrom, roadUnder(game, player) - up);
  player.y = blowRush.climbFrom + (top - blowRush.climbFrom) * Math.min(1, along * 2);
  blowRush.top = player.y;

  leaveUltShadow(player);
}

export function dropDown(game, player, { along, sprite }) {
  const { top } = player.blowRush;
  player.y = top + (roadUnder(game, player) - top) * along;
  leaveUltShadow(player, { sprite });
}
