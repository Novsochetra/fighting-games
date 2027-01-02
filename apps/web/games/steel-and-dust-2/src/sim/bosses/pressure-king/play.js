import { PRESSURE_KING_KIT } from '../../../data/enemies/boss-kits/pressure-king.js';
import { moveLength } from '../../../data/moves/define-move.js';
import { playBombs } from './bombs.js';
import { playCrusher } from './crusher.js';
import { playDrillRun } from './drill.js';
import { beginTick, duelOf } from './duel.js';
import { playFlood } from './flood.js';
import { playHarpoon } from './harpoon.js';
import { dropLoose } from './loose.js';
import { playNext } from './next-move.js';
import { playOpen, playStruck } from './open.js';
import { playPressure } from './pressure.js';
import { playTurn, playWait, playWalk } from './walk.js';
import { playVent, playWake } from './wake.js';

const ACTS = {
  wake: playWake,
  wait: playWait,
  turn: playTurn,
  walk: playWalk,
  harpoon: playHarpoon,
  crusher: playCrusher,
  drill: playDrillRun,
  open: playOpen,
  struck: playStruck,
  bombs: playBombs,
  pressure: playPressure,
  vent: playVent,
  flood: playFlood,
};
const ROUSED = PRESSURE_KING_KIT.phaseTwo.pace;

const beginActs = (duel, { acts }) => {
  duel.acts = acts.map(({ at = 0, ...act }) => ({ ...act, age: -at, last: -at - 1 }));
};

// an act that goes by the steam or the water (`steady`) keeps their time, however fast he has become
function playAct(game, boss, act) {
  if (act.age >= 0 && act.age < act.over) {
    ACTS[act.kind](game, boss, act);
  }

  act.last = act.age;
  act.age += boss.duel.roused && !act.steady ? ROUSED : 1;
}

const allOver = ({ acts }) => acts.every(({ age, over }) => age >= over);

function playKing(game, boss, move, time) {
  const duel = duelOf(game, boss);
  if (time === 0) {
    beginActs(duel, move);
  }

  beginTick(duel);
  duel.acts.forEach((act) => playAct(game, boss, act));
  dropLoose(game, boss);
  if (boss.move === move && (allOver(duel) || time >= moveLength(move) - 1)) {
    playNext(game, boss, move);
  }
}

export const PRESSURE_KING_CUES = [[(move) => move.whose === 'king', playKing]];
