import { isFlat } from '../../../../src/sim/fighters/terrain-motion.js';
import { drownedBetween } from '../../../../src/sim/hazards/flood-shore.js';
import { exitWaiting, isRiding } from '../../../../src/sim/stage/exits.js';
import { isFightingRide } from '../../../../src/sim/stage/ride-fights.js';
import { isWall, waterAt } from '../../../../src/sim/stage/terrain.js';
import { nearestFoe } from './foes.js';

const REACH = 26;
const LOOK_AHEAD = 6;
const ABOARD = 4;
const JUMP_EVERY = 24;
const SMASH_AFTER = 90;
const NUDGE_AFTER = 300;
const ATTACK_EVERY = 8;
// a raider this far over the hero's head is on a ledge: the hero jumps to strike it
const HIGH_ABOVE = 40;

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

function fight(game, foe) {
  const hero = game.player;
  const gap = foe.x - hero.x;
  const intent = idle();

  if (Math.abs(gap) > REACH) {
    intent.move = Math.sign(gap);
    intent.jump = wallAhead(game);
    return intent;
  }

  if (Math.sign(gap) !== hero.facing) {
    intent.move = Math.sign(gap);
  }

  intent.light = game.tickCount % ATTACK_EVERY === 0;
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
  intent.jump = wallAhead(game) || memory.still % JUMP_EVERY === JUMP_EVERY - 1;
  // a strike breaks a wall a jump cannot clear
  intent.light = memory.still > SMASH_AFTER && game.tickCount % ATTACK_EVERY === 0;
  intent.nudge = memory.still > NUDGE_AFTER && direction > 0;

  return intent;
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

  if (exitWaiting(game) && zone?.exit) {
    return boardExit(game, memory, zone.exit);
  }

  return walkOn(game, memory);
}
