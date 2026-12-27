import { isFlat } from '../../../../src/sim/fighters/terrain-motion.js';
import { isBroken } from '../../../../src/sim/hazards/fences.js';
import { drownedBetween } from '../../../../src/sim/hazards/flood-shore.js';
import { isWall } from '../../../../src/sim/stage/terrain.js';
import { canJumpTo, gapAhead } from './on-deck.js';

export const REACH = 26;
// what stands this far over the hero's head is out of his reach: he jumps to strike it
export const HIGH_ABOVE = 40;

const LOOK_AHEAD = 6;
const JUMP_EVERY = 24;
const SMASH_AFTER = 90;
const NUDGE_AFTER = 300;
const ATTACK_EVERY = 8;

export const idle = () => ({ move: 0, jump: false, light: false, nudge: false });

export const strikesNow = (game) => game.tickCount % ATTACK_EVERY === 0;

export function wallAhead(game) {
  const { player, terrain } = game;
  if (isFlat(terrain) || player.airborne) {
    return false;
  }

  const aheadX = player.x + player.facing * LOOK_AHEAD;

  return (
    isWall(terrain, aheadX, player.y) ||
    (gapAhead(game, aheadX) && canJumpTo(game, aheadX)) ||
    drownedBetween(terrain, aheadX, aheadX)
  );
}

// his blows go past a gate at the top of a stair, and past thorns under his deck: he would strike at either for ever
const isLevelWith = (fence, hero) => Math.abs(fence.y - hero.y) < HIGH_ABOVE;

function isInWay({ player }, fence, direction) {
  const ahead = (fence.x - player.x) * direction;

  return !isBroken(fence) && isLevelWith(fence, player) && ahead > 0 && ahead < REACH;
}

export const isFencedIn = (game, direction) =>
  game.fences.some((fence) => !fence.low && isInWay(game, fence, direction));

export const hasToJump = (game, direction) =>
  wallAhead(game) || game.fences.some((fence) => fence.low && isInWay(game, fence, direction));

export function walkOn(game, memory, direction = 1) {
  const intent = idle();
  intent.move = direction;
  intent.jump = hasToJump(game, direction) || memory.still % JUMP_EVERY === JUMP_EVERY - 1;
  // a strike breaks a wall a jump cannot clear, and stakes or thorns across the way
  const strikes = memory.still > SMASH_AFTER || isFencedIn(game, direction);
  intent.light = strikes && strikesNow(game);
  intent.nudge = memory.still > NUDGE_AFTER && direction > 0;

  return intent;
}
