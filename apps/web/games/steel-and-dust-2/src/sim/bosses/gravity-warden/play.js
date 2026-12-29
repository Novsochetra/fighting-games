import { GRAVITY_WARDEN_KIT } from '../../../data/enemies/boss-kits/gravity-warden.js';
import { moveLength } from '../../../data/moves/define-move.js';
import { beginTick, duelOf } from './duel.js';
import { playHammer, playTwin } from './hammer.js';
import { playNext } from './next-move.js';
import { playPull } from './pull.js';
import { playHover, playRest, playStruck } from './rest.js';
import { RING_PIECES } from './ring.js';
import { playRise, playWrath } from './rise.js';
import { settle } from './settle.js';
import { playSun } from './sun.js';
import { playSweep } from './sweep.js';
import { playZero } from './zero.js';

const ACTS = {
  rise: playRise,
  hover: playHover,
  hammer: playHammer,
  twin: playTwin,
  sweep: playSweep,
  sun: playSun,
  pull: playPull,
  rest: playRest,
  struck: playStruck,
  wrath: playWrath,
  zero: playZero,
};
const ROUSED = GRAVITY_WARDEN_KIT.phaseTwo.pace;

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

function playWarden(game, boss, move, time) {
  const duel = duelOf(game, boss);
  if (time === 0) {
    beginActs(duel, move);
  }

  beginTick(duel);
  duel.acts.forEach((act) => playAct(game, boss, act));
  settle(game, boss, { down: duel.mood === 'down' ? RING_PIECES : 0 });
  if (boss.move === move && (allOver(duel) || time >= moveLength(move) - 1)) {
    playNext(game, boss, move);
  }
}

export const GRAVITY_WARDEN_CUES = [[(move) => move.whose === 'warden', playWarden]];
