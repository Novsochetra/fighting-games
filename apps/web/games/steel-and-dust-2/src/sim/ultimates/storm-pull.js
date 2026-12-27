import { CRIMSON_STORM } from '../../data/ultimates/crimson-storm.js';
import { clamp } from '../../lib/math.js';
import { applyHit } from '../combat/apply-hit.js';
import { playUltStrike } from '../combat/hit-sound.js';
import { arenaBounds } from '../fighters/arena-bounds.js';
import { CHAIN_REACH, chainFrame, isTooBig } from '../fighters/reel.js';
import { nudge } from '../fighters/terrain-motion.js';
import { shake } from '../fx/camera-fx.js';
import { footingAt } from '../stage/terrain.js';
import { ultTargets } from './common.js';
import { rushTargets } from './lion-rush.js';
import { moveAlong } from './rush-spot.js';
import { HAULED_AT } from './storm-timing.js';
import { leaveUltShadow } from './ult-shadows.js';

const { haulTicks, bite: BITE } = CRIMSON_STORM;
// px ahead of him the first raider is dragged to, and from each to the next
const HELD_AHEAD = 18;
const HELD_APART = 5;
const HELD_FARTHEST = 38;

// the biggest first, as the chain takes him to one it cannot drag
export function stormTargets(game, player) {
  const targets = rushTargets(game, player);

  return [...targets.filter(isTooBig), ...targets.filter((target) => !isTooBig(target))];
}

export function biteAll(game, player) {
  player.storm.hooked = ultTargets(game);
  playUltStrike(game, BITE, player.x);
  for (const target of player.storm.hooked) {
    const { x, y, scale } = target;
    applyHit(game, { attacker: player, target, move: BITE, x, y: y - 20 * scale });
  }

  shake(game, 3, 8);
}

function heldPlace(game, player, index) {
  const { min, max } = arenaBounds(game, player);
  const { x, facing } = player.storm.stand;
  const ahead = Math.min(HELD_AHEAD + index * HELD_APART, HELD_FARTHEST);

  return clamp(x + facing * ahead, min, max);
}

function dragTo(game, target, { x, left }) {
  nudge(game.terrain, target, (x - target.x) / left);
  Object.assign(target, { vx: 0, vy: 0 });
  if (target.airborne) {
    target.y += (footingAt(game.terrain, target.x) - target.y) / left;
  }
}

function drawChain(player, dragged, left) {
  const gaps = dragged.map((target) => Math.abs(target.x - player.x));
  const away = gaps.length ? Math.max(...gaps) : (CHAIN_REACH * left) / haulTicks;
  player.ultFrame = chainFrame(away);
}

function followChain(player, left) {
  moveAlong(player, player.storm, 1 - (left - 1) / haulTicks);
  leaveUltShadow(player);
}

export function haul(game, player, time) {
  const { spot } = player.storm;
  const goes = Boolean(spot.target && isTooBig(spot.target));
  player.storm.stand = goes ? spot : { x: player.x, facing: player.facing };

  const left = HAULED_AT - time;
  const dragged = player.storm.hooked.filter(
    (target) => !isTooBig(target) && target.state !== 'ko',
  );
  dragged.forEach((target, index) => {
    dragTo(game, target, { x: heldPlace(game, player, index), left });
  });

  if (goes) {
    followChain(player, left);
  } else {
    drawChain(player, dragged, left);
  }
}
