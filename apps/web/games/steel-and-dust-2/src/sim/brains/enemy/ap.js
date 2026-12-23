import { AP_THORNS } from '../../../data/ap.js';
import { difficultyOf } from '../../../data/difficulty.js';
import { placeFor, suits } from '../../bosses/ap-places.js';
import { flyAt, steerTo } from '../../bosses/ap-flight.js';
import { comeToRest } from '../../bosses/ap-drift.js';
import { isUp, preyOf, turnToNext } from '../../bosses/ap-prey.js';
import { facePrey, isTurning, turnTo } from '../../bosses/ap-turning.js';
import { startMove } from '../../fighters/actions.js';
import { isMissionBoss } from '../../stage/mission.js';
import { lantern } from './lantern.js';

const CALM = { pace: 1, cooldown: 1 };
const GLIDE = { most: 3.3, pull: 0.09, ease: 0.2, there: 12, least: 10, limit: 90 };
// a hero getting up is given this long before she comes for them again
const GRACE = 22;
const NEAR = 50;
// the same breath as her light's on the road
const BREATHES_EVERY = 110;

const turnOf = (boss) =>
  (boss.ai.turn ??= { stage: 'rest', time: 0, next: 0, again: 0, ultReadyAt: 0, snags: 0 });

const isBelow = (boss, share) => boss.hp <= boss.maxHp * share;

const phaseOf = (boss, { phaseTwo }) => (isBelow(boss, phaseTwo.below) ? phaseTwo : CALM);

// the first time she falls below half, she shows it before all else
function turnsNow(game, boss, { phaseTwo }) {
  if (boss.ai.turned || !isBelow(boss, phaseTwo.below)) {
    return false;
  }

  boss.ai.turned = true;
  boss.ai.turn.next = 0;
  startMove(game, boss, 'apTurns');

  return true;
}

function isUltimateReady(game, boss, { kit, turn }) {
  const { below } = kit.ultimate;

  return isMissionBoss(game, boss) && isBelow(boss, below) && game.tickCount >= turn.ultReadyAt;
}

function nextInOrder(game, boss, { kit, phase, turn, prey }) {
  const order = phase.turns ?? kit.turns;
  for (let tries = 0; tries < order.length; tries++) {
    const move = order[turn.next++ % order.length];
    if (suits(game, boss, { move, prey })) {
      return move;
    }
  }

  return 'lightsOut';
}

function chooseMove(game, boss, context) {
  const { kit, turn, phase } = context;
  if (isUltimateReady(game, boss, context)) {
    turn.ultReadyAt = game.tickCount + kit.ultimate.every;
    return kit.ultimate.move;
  }

  const move = nextInOrder(game, boss, context);
  turn.again = (phase.chains?.[move] ?? 1) - 1;

  return move;
}

const setOut = (turn, own) => Object.assign(turn, { stage: 'glide', time: 0, place: null }, own);

function rest(game, boss, context) {
  const { kit, turn, phase } = context;
  lantern(boss, { game, pace: phase.pace });
  comeToRest(boss);
  if (boss.animTime % BREATHES_EVERY === 0) {
    game.io.sfx('lureBreath', false, { x: boss.x });
  }

  const wait = kit.rest * phase.cooldown * difficultyOf(game.settings).cooldown;
  if (!isUp(context.prey)) {
    turn.time = Math.min(turn.time, wait - GRACE);
  } else if (turn.time >= wait) {
    const prey = turnToNext(game, boss);
    setOut(turn, { move: chooseMove(game, boss, { ...context, prey }) });
  }
}

const isStale = (place, prey) =>
  place === null || place.follows || Math.abs(place.x - prey.x) < NEAR;

function begin(game, boss, { phase, turn }) {
  Object.assign(turn, { stage: 'move', time: 0, snags: boss.ai.snags ?? 0 });
  facePrey(game, boss);
  startMove(game, boss, phase.swaps?.[turn.move] ?? turn.move);
}

// she never makes a hero wait long for it, and looks at them before it
function beginOnceFacing(game, boss, context) {
  if (!isTurning(boss) || context.turn.time >= GLIDE.limit) {
    begin(game, boss, context);
  }
}

function glide(game, boss, context) {
  const { turn, prey, phase } = context;
  if (isStale(turn.place, prey)) {
    turn.place = placeFor(game, boss, { move: turn.move, prey });
  }

  if (!turn.place) {
    comeToRest(boss, 0);
    beginOnceFacing(game, boss, context);
    return;
  }

  const { x, height } = turn.place;
  steerTo(boss, x, { ...GLIDE, most: GLIDE.most * phase.pace });
  flyAt(boss, height);
  boss.state = 'walk';

  const left = Math.abs(boss.x - x);
  comeToRest(boss, left);
  if ((left < GLIDE.there && turn.time >= GLIDE.least) || turn.time >= GLIDE.limit) {
    beginOnceFacing(game, boss, context);
  }
}

// thorns that have torn her she minds for a few moves, then forgets
function minds(boss, isSnagged) {
  const left = Math.max(0, (boss.ai.wary ?? 0) - 1);
  boss.ai.wary = isSnagged ? AP_THORNS.wary : left;
}

// back from a move: a swoop that was not caught may be followed by another
function comeBack(_game, boss, { turn }) {
  const isSnagged = (boss.ai.snags ?? 0) > turn.snags;
  minds(boss, isSnagged);

  if (turn.again > 0 && !isSnagged) {
    setOut(turn, { again: turn.again - 1 });
  } else {
    Object.assign(turn, { stage: 'rest', time: 0, again: 0 });
  }
}

const STAGES = { rest, glide, move: comeBack };

// she takes her turns: a rest adrift, a glide to where the next move starts, and the move
export function thinkAp(game, boss, { kit }) {
  const turn = turnOf(boss);
  if (!boss.ai.greeted) {
    boss.ai.greeted = true;
    startMove(game, boss, kit.greeting);
    return;
  }

  if (turnsNow(game, boss, kit)) {
    return;
  }

  const prey = preyOf(game, boss);
  turnTo(boss, prey);
  turn.time++;
  STAGES[turn.stage](game, boss, { kit, phase: phaseOf(boss, kit), turn, prey });
}
