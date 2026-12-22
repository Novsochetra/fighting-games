import { SINGHA_MOVES } from '../../data/enemies/moves/singha-moves.js';
import { activeEnd } from '../../data/moves/define-move.js';
import { startMove } from '../fighters/actions.js';
import { arenaBounds } from '../fighters/arena-bounds.js';
import { heroNear } from '../coop/heroes.js';
import { WAVE_SPEED } from '../hazards/roar-waves.js';
import { floorSpot, nearestPlinth, plinthSpot } from './pair-ground.js';
import { gatherAtEnds } from './pair-cross.js';
import { isFree, springTo } from './pair-state.js';

const FLANK = 104;
const ROUNDS = 3;
// the Watcher lands this long after the Roarer's wave reaches the hero: too late for one who only
// jumped on the spot, in time for one who moved
const AFTER_WAVE = 18;

export function partWays({ lead, twin }) {
  lead.ai.waits = false;
  twin.ai.waits = false;
  twin.hitTargets = new Set();
}

const bothFree = ({ lead, twin }) => isFree(lead) && isFree(twin);
const isPerched = ({ move, moveTime }) => move?.id === 'lionPerch' && moveTime >= move.perched[0];

function climbToPerch(game, { twin }) {
  if (!isFree(twin)) {
    return 'climb';
  }

  twin.ai.waits = true;
  startMove(game, twin, 'lionPerch');

  return 'call';
}

function callDown(game, { lead, twin }, order) {
  if (!isPerched(twin) || !isFree(lead)) {
    return 'call';
  }

  const hero = heroNear(game, lead.x);
  lead.facing = hero.x >= lead.x ? 1 : -1;
  startMove(game, lead, 'lionCall');

  const arrives = lead.move.roarWaves[0] + Math.abs(hero.x - lead.x) / WAVE_SPEED;
  const falls = SINGHA_MOVES.lionDrop.startup;
  order.dropAt = order.time + Math.max(0, Math.round(arrives + AFTER_WAVE - falls));

  return 'drop';
}

function letDrop(_game, { twin }, order) {
  if (order.time < order.dropAt) {
    return 'drop';
  }

  twin.ai.waits = false;
  if (isPerched(twin)) {
    twin.moveTime = activeEnd(twin.move);
  }

  return 'landing';
}

function nextRound(game, pair, order) {
  if (!bothFree(pair)) {
    return 'landing';
  }

  order.round = (order.round ?? 0) + 1;
  if (order.round < (order.rounds ?? 1)) {
    return 'climb';
  }

  if (order.rounds) {
    startMove(game, pair.lead, 'lionSpent');
    startMove(game, pair.twin, 'lionSpent');
  }

  return null;
}

// a round whose leap has begun is over once either is thrown; one still to begin waits for them
export const missRound = (step) => (step === 'climb' ? 'climb' : 'landing');

const ROAR_AND_LEAP = { climb: climbToPerch, call: callDown, drop: letDrop, landing: nextRound };

function climbPlinth(game, { tired }) {
  if (!isFree(tired)) {
    return 'climb';
  }

  const spot = plinthSpot(game, tired.ai.ground, nearestPlinth(tired.ai.ground, tired.x));
  springTo(game, tired, { move: 'lionClimb', spot });

  return 'closing';
}

function closeOver(_game, { tired }) {
  const { move } = tired;

  return move?.id === 'lionClimb' || (move?.sitsAt && tired.moveTime < move.sitsAt)
    ? 'closing'
    : null;
}

function springOver(game, _pair, { lion }) {
  const hero = heroNear(game, lion.x);
  const side = hero.x >= lion.x ? 1 : -1;
  springTo(game, lion, { move: 'lionBound', spot: floorSpot(game, lion, hero.x + side * FLANK) });

  return 'landing';
}

// what the two do together, each a step at a time: a step gives the next one's name, or null once
// the order is done
const ORDERS = {
  cross: { gather: gatherAtEnds, landing: (_game, pair) => (bothFree(pair) ? null : 'landing') },
  leap: ROAR_AND_LEAP,
  trial: ROAR_AND_LEAP,
  sit: { climb: climbPlinth, closing: closeOver },
  flank: {
    climb: springOver,
    landing: (_game, _pair, { lion }) => (isFree(lion) ? null : 'landing'),
  },
};

const FIRST_STEP = { cross: 'gather' };

export function orderOf(kind, extra = {}) {
  return {
    kind,
    step: FIRST_STEP[kind] ?? 'climb',
    time: 0,
    ...(kind === 'trial' && { rounds: ROUNDS }),
    ...extra,
  };
}

export function followOrder(game, pair) {
  const { order } = pair;
  order.time++;
  order.step = ORDERS[order.kind][order.step](game, pair, order);

  return order.step !== null;
}

export function canFlank(game, lion) {
  const hero = heroNear(game, lion.x);
  const { min, max } = arenaBounds(game, lion);

  return hero.x >= lion.x ? max - hero.x > FLANK / 2 : hero.x - min > FLANK / 2;
}
