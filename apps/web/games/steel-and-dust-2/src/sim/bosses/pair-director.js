import { allHeroesDown } from '../coop/heroes.js';
import { bossTurned } from '../brains/enemy/boss-kit.js';
import { isFightOver } from '../stage/loot-time.js';
import { followOrder, missRound, partWays } from './pair-orders.js';
import { newPair, planCalm, planTurned } from './pair-plan.js';
import {
  isAsleep,
  isStriking,
  isUpset,
  lionsOf,
  pairOf,
  sameTarget,
  waveIsComing,
} from './pair-state.js';

// after an order that came to nothing they fight on for a while before the next
const REGROUP = 150;
const ORDER_LIMIT = { cross: 420, leap: 480, trial: 1300, sit: 260, flank: 160 };
// a breath between one's blow and the other's wind-up
const BREATH = 24;

function boundBy(pair) {
  const { order } = pair;
  if (!order) {
    return [];
  }

  if (order.kind === 'sit') {
    return [pair.tired];
  }

  return order.lion ? [order.lion] : lionsOf(pair);
}

function dropOrder(game, pair) {
  partWays(pair);
  Object.assign(pair, { order: null, teamAt: game.tickCount + REGROUP });
}

function breakOff(game, pair) {
  if (pair.order.kind !== 'trial') {
    dropOrder(game, pair);
    return;
  }

  pair.twin.ai.waits = false;
  pair.order.step = missRound(pair.order.step);
}

// one already under way is given twice as long, so it is played out rather than cut short
function isStuck({ kind, step, time }) {
  const limit = ORDER_LIMIT[kind];

  return time > (step === 'landing' ? 2 * limit : limit);
}

function runOrder(game, pair) {
  if (isStuck(pair.order)) {
    dropOrder(game, pair);
    return;
  }

  if (boundBy(pair).some(isUpset)) {
    breakOff(game, pair);
  }

  if (!pair.order) {
    return;
  }

  if (!followOrder(game, pair)) {
    partWays(pair);
    pair.order = null;
  }
}

function direct(game, lead) {
  lead.ai.pair ??= newPair(game, lead);
  const { pair } = lead.ai;

  if (lionsOf(pair).some(isStriking) || waveIsComing(game)) {
    pair.quietUntil = game.tickCount + BREATH;
  }

  if (pair.order) {
    runOrder(game, pair);
  } else if (bossTurned(lead)) {
    planTurned(game, pair);
  } else {
    planCalm(game, pair);
  }
}

const isIdlePair = (game) => isFightOver(game) || allHeroesDown(game) || game.mode !== 'play';

// one mind for two bodies: which of a pair is stone, when they change places, and what they do
// together; what each does by itself is its kit's (boss-kits/singha.js)
export function directPairs(game) {
  if (isIdlePair(game)) {
    return;
  }

  for (const lead of game.fighters.filter((fighter) => fighter.twin && !fighter.lead)) {
    if (lead.state !== 'ko' && !lead.entering && !isAsleep(lead)) {
      direct(game, lead);
    }
  }
}

// at its end of the terrace it waits for the other to reach its own
export const standsReady = (lion) => pairOf(lion)?.order?.step === 'gather';

export function holdsForTwin(game, lion) {
  const pair = pairOf(lion);
  if (!pair) {
    return false;
  }

  if (boundBy(pair).includes(lion)) {
    return true;
  }

  return sameTarget(game, lion) && (isStriking(lion.twin) || game.tickCount < pair.quietUntil);
}
