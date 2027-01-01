import { SIGNAL_TYRANT_KIT } from '../../../data/enemies/boss-kits/signal-tyrant.js';
import { moveLength } from '../../../data/moves/define-move.js';
import { lightShip, mindTheDig } from './crown.js';
import { beginTick, duelOf } from './duel.js';
import { playFull } from './full-signal.js';
import { playLeap } from './leap.js';
import { playNext } from './next-move.js';
import { playRake } from './rake.js';
import { playRest, playSlip, playStruck } from './rest.js';
import { playRise } from './rise.js';
import { playShot } from './shot.js';
import { playSky } from './sky.js';
import { turnSlab } from './slab.js';
import { playStand } from './stand.js';
import { playThread } from './thread.js';
import { playWrath } from './wrath.js';

const ACTS = {
  rise: playRise,
  stand: playStand,
  rake: playRake,
  shot: playShot,
  leap: playLeap,
  sky: playSky,
  thread: playThread,
  full: playFull,
  rest: playRest,
  struck: playStruck,
  slip: playSlip,
  wrath: playWrath,
};
const ROUSED = SIGNAL_TYRANT_KIT.phaseTwo.pace;

const beginActs = (duel, { acts }) => {
  duel.acts = acts.map(({ at = 0, ...act }) => ({ ...act, age: -at, last: -at - 1 }));
};

function playAct(game, boss, act) {
  if (act.age >= 0 && act.age < act.over) {
    ACTS[act.kind](game, boss, act);
  }

  act.last = act.age;
  act.age += boss.duel.roused ? ROUSED : 1;
}

const allOver = ({ acts }) => acts.every(({ age, over }) => age >= over);

function playTyrant(game, boss, move, time) {
  const duel = duelOf(game, boss);
  if (time === 0) {
    beginActs(duel, move);
    duel.eyes = 0;
    duel.above = 0;
  }

  beginTick(duel);
  for (const act of duel.acts) {
    playAct(game, boss, act);
    if (boss.move !== move) {
      return;
    }
  }

  turnSlab(duel.slab);
  mindTheDig(game, boss);
  lightShip(boss);
  if (allOver(duel) || time >= moveLength(move) - 1) {
    playNext(game, boss, move);
  }
}

export const SIGNAL_TYRANT_CUES = [[(move) => move.whose === 'tyrant', playTyrant]];
