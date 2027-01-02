import { SIGNAL_TYRANT_KIT } from '../../../data/enemies/boss-kits/signal-tyrant.js';
import { moveLength } from '../../../data/moves/define-move.js';
import { allOver, beginActs, playActs } from '../duel-acts.js';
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
const PLAYED = { kinds: ACTS, roused: SIGNAL_TYRANT_KIT.phaseTwo.pace };

function playTyrant(game, boss, move, time) {
  const duel = duelOf(game, boss);
  if (time === 0) {
    beginActs(duel, move);
    duel.eyes = 0;
    duel.above = 0;
  }

  beginTick(duel);
  if (!playActs(game, boss, PLAYED)) {
    return;
  }

  turnSlab(duel.slab);
  mindTheDig(game, boss);
  lightShip(boss);
  if (allOver(duel) || time >= moveLength(move) - 1) {
    playNext(game, boss, move);
  }
}

export const SIGNAL_TYRANT_CUES = [[(move) => move.whose === 'tyrant', playTyrant]];
