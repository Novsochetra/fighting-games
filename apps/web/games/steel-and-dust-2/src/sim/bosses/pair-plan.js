import { activeEnd } from '../../data/moves/define-move.js';
import { heroNear } from '../coop/heroes.js';
import { startMove } from '../fighters/actions.js';
import { canFlank, orderOf } from './pair-orders.js';
import { isAsleep, isFree, isTurnedToStone, isUpset, lionsOf } from './pair-state.js';

// a turn as stone lasts this long, or until this much of the bar is gone
const CHANGE_EVERY = 780;
const CHANGE_SHARE = 0.12;
const TEAM_EVERY = 420;
const TEAM_FIRST = 260;
const SAME_SIDE_TICKS = 110;
const TEAM_MOVES = ['leap', 'cross', 'cross'];

const shareOf = (lead) => lead.hp / lead.maxHp;

export function newPair(game, lead) {
  return {
    lead,
    twin: lead.twin,
    order: null,
    tired: lead.twin,
    changeAt: game.tickCount + CHANGE_EVERY,
    changeBelow: shareOf(lead) - CHANGE_SHARE,
    teamAt: null,
    teamMoves: 0,
    quietUntil: 0,
    sameSide: 0,
  };
}

const inStone = (pair) => lionsOf(pair).find(isTurnedToStone) ?? null;

// one still asleep from before the fight wakes as its leader did; one whose turn is over cracks open
function wake(game, lion) {
  if (isAsleep(lion)) {
    startMove(game, lion, 'lionWake');
  } else if (lion.moveTime < activeEnd(lion.move)) {
    lion.moveTime = activeEnd(lion.move);
  }
}

function changePlaces(game, pair, stone) {
  pair.tired = stone.twin;
  wake(game, stone);
  pair.order = orderOf('cross');
}

export function planCalm(game, pair) {
  const stone = inStone(pair);
  if (!stone && isUpset(pair.tired)) {
    return;
  }

  if (!stone) {
    pair.order = orderOf('sit');
    pair.changeAt = game.tickCount + CHANGE_EVERY;
    pair.changeBelow = shareOf(pair.lead) - CHANGE_SHARE;
    return;
  }

  const due = game.tickCount >= pair.changeAt || shareOf(pair.lead) <= pair.changeBelow;
  if (due && !isUpset(stone.twin)) {
    changePlaces(game, pair, stone);
  }
}

function watchSides(game, pair) {
  const [first, second] = lionsOf(pair);
  const hero = heroNear(game, first.x);
  const together = (first.x - hero.x) * (second.x - hero.x) > 0;
  pair.sameSide = together ? pair.sameSide + 1 : 0;

  const further = Math.abs(first.x - hero.x) > Math.abs(second.x - hero.x) ? first : second;
  if (pair.sameSide > SAME_SIDE_TICKS && isFree(further) && canFlank(game, further)) {
    pair.sameSide = 0;
    pair.order = orderOf('flank', { lion: further });
  }
}

export function planTurned(game, pair) {
  const stone = inStone(pair);
  if (stone) {
    wake(game, stone);
  }

  pair.teamAt ??= game.tickCount + TEAM_FIRST;
  if (stone || game.tickCount < pair.teamAt || lionsOf(pair).some(isUpset)) {
    watchSides(game, pair);
    return;
  }

  pair.order = orderOf(TEAM_MOVES[pair.teamMoves % TEAM_MOVES.length]);
  pair.teamMoves++;
  pair.teamAt = game.tickCount + TEAM_EVERY;
}
