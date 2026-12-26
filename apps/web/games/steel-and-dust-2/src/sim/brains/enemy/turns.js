import { difficultyOf } from '../../../data/difficulty.js';
import { onOneLevel } from '../../fighters/terrain-motion.js';
import { releaseToken, takeToken } from '../../fighters/tokens.js';
import { missionOf } from '../../stage/mission.js';
import { heroNear } from '../../coop/heroes.js';
import { standsFirst } from './line-order.js';

// how often, a tick, a raider who may strike takes a turn that is free
const TAKES = 0.03;
// nobody is struck at by more than two at once, whatever the difficulty
const MOST_AT_ONCE = 2;
// ticks a turn is kept by one the hero has just got away from
const LOST = 20;
// ticks he lets the others have it, once he has held it for nothing
const YIELDS = 40;

const turnsOf = (game) => missionOf(game).crew?.turns;

const canReach = (game, raider, { distance, rule }) =>
  distance <= rule.near && onOneLevel(game.terrain, raider, heroNear(game, raider.x));

function giveBack(game, raider, { distance, rule }) {
  const { ai } = raider;
  ai.turnHeld = (ai.turnHeld ?? 0) + 1;
  ai.turnLost = canReach(game, raider, { distance, rule }) ? 0 : (ai.turnLost ?? 0) + 1;
  if (ai.turnHeld > rule.holds) {
    Object.assign(ai, { waited: 0, cooldown: YIELDS });
  }

  if (ai.turnHeld > rule.holds || ai.turnLost > LOST) {
    releaseToken(game, raider);
  }
}

// one on each side of the hero at a time, and he who has waited longest there
function askForTurn(game, raider, { distance, rule }) {
  const { ai, def } = raider;
  Object.assign(ai, { turnHeld: 0, turnLost: 0 });
  ai.waited = (ai.waited ?? 0) + 1;
  if (def.ranged || ai.cooldown > 0 || !canReach(game, raider, { distance, rule })) {
    return;
  }

  if (standsFirst(game, raider, rule.near) && Math.random() < rule.takes) {
    takeToken(game, raider);
  }
}

// who may strike: on most roads any raider now and then, wherever he stands. On a road that asks
// (`crew.turns`) only one who can reach the hero soon, and he gives the turn back when nothing comes of it
export function thinkTurn(game, raider, { distance, playerDown }) {
  const rule = turnsOf(game);
  if (rule && raider.hasToken) {
    giveBack(game, raider, { distance, rule });
  } else if (rule && !playerDown) {
    askForTurn(game, raider, { distance, rule });
  } else if (!raider.hasToken && raider.ai.cooldown <= 0 && !playerDown && Math.random() < TAKES) {
    takeToken(game, raider);
  }
}

export function mayStrike(game, raider) {
  if (!turnsOf(game)) {
    return true;
  }

  const most = Math.min(MOST_AT_ONCE, difficultyOf(game.settings).tokens);
  const striking = game.fighters.filter(
    (other) => other !== raider && other.side === raider.side && other.state === 'attack',
  );

  return striking.length < most;
}

// one who throws needs no turn on such a road: he has a clock of his own (`throwsEvery`)
export function countToThrow(game, raider) {
  const rule = turnsOf(game);
  if (!rule) {
    return raider.hasToken && raider.ai.cooldown <= 0;
  }

  const { ai } = raider;
  ai.throwsIn = Math.max(0, (ai.throwsIn ?? rule.throwsFirst) - 1);

  return ai.throwsIn === 0 && mayStrike(game, raider);
}

// whoever begins a blow has had his turn, and waits behind the others for the next
export function countBlow(game, raider) {
  raider.ai.waited = 0;
  raider.ai.throwsIn = turnsOf(game)?.throwsEvery ?? 0;
}
