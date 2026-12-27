import { applyHit } from '../combat/apply-hit.js';
import { playUltStrike } from '../combat/hit-sound.js';
import { rushTargets } from './lion-rush.js';
import { blowAt } from './blow-list.js';
import { moveAlong, rushSpot, rushTarget } from './rush-spot.js';
import { leaveUltShadow } from './ult-shadows.js';

// how far on he goes with nobody there
const STEP_ON = 10;
const STEP_TICKS = 3;
const BODY_MIDDLE = 20;

export const middleOf = ({ x, y, scale }) => ({ x, y: y - BODY_MIDDLE * scale });

export function sparkAt(game, player, { x, y }) {
  const { facing, blowRush } = player;
  player.blowBursts.push({ sprite: blowRush.spark, x, y, facing, born: game.tickCount });
}

export function strikeOne(game, player, { target, move, ahead }) {
  const at = target
    ? middleOf(target)
    : middleOf({ x: player.x + player.facing * ahead, y: player.y, scale: 1 });
  playUltStrike(game, move, at.x);
  if (target) {
    applyHit(game, { attacker: player, target, move, ...at });
  }

  sparkAt(game, player, at);
}

export function headFor(game, player, { index, reach }) {
  const { blowRush } = player;
  blowRush.from = { x: player.x, y: player.y };
  blowRush.spot = rushSpot(game, player, {
    target: rushTarget(blowRush, index),
    reach,
    stepOn: STEP_ON,
  });
  player.facing = blowRush.spot.facing;
}

export function startBlowRush(game, player, { reach, spark }) {
  player.blowRush = { targets: rushTargets(game, player), from: null, spot: null, spark };
  headFor(game, player, { index: 0, reach });
}

export function runBlowList(game, player, { list, time, move }) {
  const blow = blowAt(list, time);
  if (time === blow.start) {
    headFor(game, player, { index: list.indexOf(blow), reach: blow.reach });
  }

  const since = time - blow.start;
  if (since < STEP_TICKS) {
    moveAlong(player, player.blowRush, (since + 1) / STEP_TICKS);
    leaveUltShadow(player);
  }

  if (time === blow.strikeAt) {
    strikeOne(game, player, { target: player.blowRush.spot.target, move, ahead: blow.reach });
  }
}
