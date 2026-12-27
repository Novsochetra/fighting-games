import { THOUSAND_CUTS } from '../../data/ultimates/thousand-cuts.js';
import { clamp } from '../../lib/math.js';
import { playUltStrike } from '../combat/hit-sound.js';
import { arenaBounds } from '../fighters/arena-bounds.js';
import { footingAt } from '../stage/terrain.js';
import { addBurst } from '../summons/bursts.js';
import { strikeTarget } from '../summons/strike.js';
import { ultTargets } from './common.js';
import { leaveUltShadow } from './ult-shadows.js';

const { leapAt, leapHeight, leapReach, leapOpen, landAt } = THOUSAND_CUTS;
const { turnAfter, turnEvery, turnReach, turn: TURN } = THOUSAND_CUTS;
const SHADOW_EVERY = 3;
// with no ring of light round him, or the rings would lie over one another
const SHADOW_FRAME = ['dav_wheel', 0];
const BODY_MIDDLE = 18;

const leapProgress = (time) => clamp((time - leapAt) / (landAt - leapAt), 0, 1);

// how high the leap has carried him: he hangs at the top of it, then drops onto the road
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
  const ahead = targets
    .map((target) => (target.x - player.x) * player.facing)
    .filter((distance) => distance >= 0);
  if (!ahead.length) {
    return leapOpen;
  }

  const middle = ahead.reduce((sum, distance) => sum + distance, 0) / ahead.length;

  return clamp(middle, ...leapReach);
}

export function startWheelLeap(game, player) {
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
  game.io.sfx('heavyAngkorCharge');
}

function strikeAround(game, player) {
  const near = ultTargets(game).filter(({ x }) => Math.abs(x - player.x) <= turnReach);
  game.io.sfx('heavyAngkorRelease', true, { x: player.x });
  if (near.length) {
    playUltStrike(game, TURN, player.x);
  }

  for (const target of near) {
    const direction = Math.sign(target.x - player.x) || player.facing;
    strikeTarget(game, { x: player.x, direction, side: 'player' }, { target, move: TURN });
    addBurst(game, {
      sprite: 'angkorBlast',
      x: target.x,
      y: target.y - BODY_MIDDLE * target.scale,
    });
  }
}

export function wheelThrough(game, player, time) {
  const { fromX, fromY, toX, toY } = player.leap;
  const progress = leapProgress(time);
  player.x = fromX + (toX - fromX) * progress;
  player.y = fromY + (toY - fromY) * progress - leapLift(time);

  const since = time - leapAt;
  if (since > 0 && since % SHADOW_EVERY === 0) {
    leaveUltShadow(player, { sprite: SHADOW_FRAME });
  }

  if (since >= turnAfter && (since - turnAfter) % turnEvery === 0) {
    strikeAround(game, player);
  }
}
