import { THOUSAND_CUTS } from '../../data/ultimates/thousand-cuts.js';
import { clamp } from '../../lib/math.js';
import { arenaBounds } from '../fighters/arena-bounds.js';
import { footingAt } from '../stage/terrain.js';
import { ultTargets } from './common.js';
import { SWORD_ROW } from './cut-timing.js';

const { leapAt, leapHeight, leapShort, leapReach, leapOpen, chopAt } = THOUSAND_CUTS;
const SHADOW_EVERY = 3;
const SHADOW_LIFE = 9;

const leapProgress = (time) => clamp((time - leapAt) / (chopAt - leapAt), 0, 1);

// how high the leap has carried him: he hangs at the top of it, then drops onto the chop
export function leapLift(time) {
  const fromTop = Math.abs(2 * leapProgress(time) - 1);

  return leapHeight * (1 - fromTop ** 3);
}

export function sideToStrike(player, targets) {
  const sideOf = (target) => (target.x >= player.x ? 1 : -1);
  const [nearest] = [...targets].sort(
    (first, second) => Math.abs(first.x - player.x) - Math.abs(second.x - player.x),
  );
  if (!nearest) {
    return player.facing;
  }

  const balance = targets.reduce((sum, target) => sum + sideOf(target), 0);

  return Math.sign(balance) || sideOf(nearest);
}

export function reachOf(player, targets) {
  const away = targets
    .map((target) => (target.x - player.x) * player.facing)
    .filter((distance) => distance >= 0);

  return away.length ? clamp(Math.min(...away) - leapShort, ...leapReach) : leapOpen;
}

function startLeap(game, player) {
  const targets = ultTargets(game);
  player.facing = sideToStrike(player, targets);

  const { min, max } = arenaBounds(game, player);
  const toX = clamp(player.x + player.facing * reachOf(player, targets), min, max);

  player.leap = {
    fromX: player.x,
    fromY: player.y,
    toX,
    toY: footingAt(game.terrain, toX),
  };
}

function leaveShadow(player) {
  const { x, y, facing, ultFrame: sprite } = player;
  player.afterimages.push({
    x,
    y,
    facing,
    sprite,
    row: SWORD_ROW,
    life: SHADOW_LIFE,
    statue: true,
    crisp: true,
  });
}

export function runLeap(game, player, time) {
  if (time === leapAt) {
    startLeap(game, player);
  }

  const { fromX, fromY, toX, toY } = player.leap;
  const progress = leapProgress(time);
  player.x = fromX + (toX - fromX) * progress;
  player.y = fromY + (toY - fromY) * progress - leapLift(time);

  if (time > leapAt && time < chopAt && time % SHADOW_EVERY === 0) {
    leaveShadow(player);
  }
}
