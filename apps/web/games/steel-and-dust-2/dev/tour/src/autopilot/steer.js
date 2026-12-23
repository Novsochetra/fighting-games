import { toppleSpan } from '../../../../src/data/topples.js';
import { isFlat } from '../../../../src/sim/fighters/terrain-motion.js';
import { drownedBetween } from '../../../../src/sim/hazards/flood-shore.js';
import { isBroken } from '../../../../src/sim/hazards/fences.js';
import { exitWaiting, isRiding } from '../../../../src/sim/stage/exits.js';
import { isFightingRide } from '../../../../src/sim/stage/ride-fights.js';
import { isWall, waterAt } from '../../../../src/sim/stage/terrain.js';
import { nearestFoe } from './foes.js';
import { shoreToStrike, toppleComing } from './shores.js';

const REACH = 26;
const LOOK_AHEAD = 6;
const ABOARD = 4;
const JUMP_EVERY = 24;
const SMASH_AFTER = 90;
const NUDGE_AFTER = 300;
const ATTACK_EVERY = 8;
// a raider this far over the hero's head is on a ledge: the hero jumps to strike it
const HIGH_ABOVE = 40;
// how near a shore he strikes it from, and how far past its ends he stands clear of a falling one
const SHORE_REACH = 20;
const CLEAR = 14;
// a shore he cannot get at in this long is left up, and he goes on without the bridge
const GIVE_UP_AFTER = 420;

const idle = () => ({ move: 0, jump: false, light: false, nudge: false });

function wallAhead(game) {
  const { player, terrain } = game;
  if (isFlat(terrain) || player.airborne) {
    return false;
  }

  const aheadX = player.x + player.facing * LOOK_AHEAD;

  return (
    isWall(terrain, aheadX, player.y) ||
    waterAt(terrain, aheadX) !== null ||
    drownedBetween(terrain, aheadX, aheadX)
  );
}

// on a deck that leads over the fence (`ownFloor`) his blows would not reach it
const isOverFence = ({ ownFloor, y }, hero) => Boolean(ownFloor) && y - hero.y > HIGH_ABOVE;

function isInWay({ player }, fence, direction) {
  const ahead = (fence.x - player.x) * direction;

  return !isBroken(fence) && ahead > 0 && ahead < REACH;
}

const isFencedIn = (game, direction) =>
  game.fences.some(
    (fence) => !fence.low && !isOverFence(fence, game.player) && isInWay(game, fence, direction),
  );

const hasToJump = (game, direction) =>
  wallAhead(game) || game.fences.some((fence) => fence.low && isInWay(game, fence, direction));

const strikesNow = (game) => game.tickCount % ATTACK_EVERY === 0;

function fight(game, foe) {
  const hero = game.player;
  const gap = foe.x - hero.x;
  const intent = idle();

  if (Math.abs(gap) > REACH) {
    intent.move = Math.sign(gap);
    intent.jump = hasToJump(game, intent.move);
    intent.light = isFencedIn(game, intent.move) && strikesNow(game);
    return intent;
  }

  if (Math.sign(gap) !== hero.facing) {
    intent.move = Math.sign(gap);
  }

  intent.light = strikesNow(game);
  intent.jump = hero.y - foe.y > HIGH_ABOVE;

  return intent;
}

// a lift or giving floor moves only once the hero stands on it, so he must get on
function boardExit(game, memory, exit) {
  const gap = exit.x + exit.width / 2 - game.player.x;
  if (Math.abs(gap) <= ABOARD) {
    return idle();
  }

  return walkOn(game, memory, Math.sign(gap));
}

function walkOn(game, memory, direction = 1) {
  const intent = idle();
  intent.move = direction;
  intent.jump = hasToJump(game, direction) || memory.still % JUMP_EVERY === JUMP_EVERY - 1;
  // a strike breaks a wall a jump cannot clear, and stakes or thorns across the way
  const strikes = memory.still > SMASH_AFTER || isFencedIn(game, direction);
  intent.light = strikes && strikesNow(game);
  intent.nudge = memory.still > NUDGE_AFTER && direction > 0;

  return intent;
}

function keepClear(game, topple) {
  const { from, to } = toppleSpan(topple);
  const { x } = game.player;
  const intent = idle();
  if (x > from - CLEAR && x < to + CLEAR) {
    intent.move = x < (from + to) / 2 ? -1 : 1;
    intent.jump = wallAhead(game);
  }

  return intent;
}

function fellShore(game, memory, shore) {
  const hero = game.player;
  const gap = shore.x - hero.x;
  if (Math.abs(gap) > SHORE_REACH) {
    return walkOn(game, memory, Math.sign(gap));
  }

  const intent = idle();
  intent.move = gap && Math.sign(gap) !== hero.facing ? Math.sign(gap) : 0;
  intent.light = game.tickCount % ATTACK_EVERY === 0;
  intent.jump = hero.y - shore.y > HIGH_ABOVE;

  return intent;
}

function steerBridge(game, memory) {
  const coming = toppleComing(game);
  if (coming) {
    return keepClear(game, coming);
  }

  const shore = shoreToStrike(game, memory.leftUp);
  if (shore && memory.still > GIVE_UP_AFTER) {
    memory.leftUp.add(shore);
    memory.still = 0;
  }

  return shore && fellShore(game, memory, shore);
}

const onlyRides = (game) => isRiding(game) && !isFightingRide(game);

export function steer(game, memory, zone) {
  if (game.mode !== 'play' || onlyRides(game) || game.player.state === 'ko') {
    return idle();
  }

  const foe = nearestFoe(game);
  if (foe) {
    return fight(game, foe);
  }

  if (isRiding(game)) {
    return idle();
  }

  const felling = steerBridge(game, memory);
  if (felling) {
    return felling;
  }

  if (exitWaiting(game) && zone?.exit) {
    return boardExit(game, memory, zone.exit);
  }

  return walkOn(game, memory);
}
