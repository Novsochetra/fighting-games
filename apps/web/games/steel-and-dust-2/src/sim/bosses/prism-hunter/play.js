import { moveLength } from '../../../data/moves/define-move.js';
import { playHighBeam, playLowBeam } from './beams.js';
import { playCage } from './cage.js';
import { playDarts } from './darts.js';
import { beginTick, duelOf } from './duel.js';
import { playHop } from './hop.js';
import { playKneel, playLongKneel, playStruck } from './kneel.js';
import { playLeap } from './leap.js';
import { moveMirrors } from './mirrors.js';
import { playNext } from './next-move.js';
import { playRise, playSleep } from './rise.js';
import { playShot } from './shot.js';
import { playStand } from './stand.js';
import { playThrust } from './thrust.js';
import { playWrath } from './wrath.js';

const ACTS = {
  sleep: playSleep,
  rise: playRise,
  stand: playStand,
  hop: playHop,
  thrust: playThrust,
  lowBeam: playLowBeam,
  highBeam: playHighBeam,
  shot: playShot,
  leap: playLeap,
  darts: playDarts,
  cage: playCage,
  kneel: playKneel,
  longKneel: playLongKneel,
  struck: playStruck,
  wrath: playWrath,
};

const beginActs = (acts) => acts.map(({ at = 0, ...act }) => ({ ...act, age: -at, last: -at - 1 }));

function playAct(game, boss, act) {
  if (act.age >= 0 && act.age < act.over) {
    ACTS[act.kind](game, boss, act);
  }

  act.last = act.age;
  act.age += boss.duel.pace;
}

const allOver = ({ acts }) => acts.every(({ age, over }) => age >= over);

function playHunter(game, boss, move, time) {
  const duel = duelOf(game, boss);
  if (time === 0) {
    Object.assign(duel, { acts: beginActs(move.acts), above: 0 });
    boss.parts = null;
  }

  beginTick(game, duel);
  for (const act of duel.acts) {
    playAct(game, boss, act);
    if (boss.move !== move) {
      return;
    }
  }

  moveMirrors(game, boss);
  if (allOver(duel) || time >= moveLength(move) - 1) {
    playNext(game, boss, move);
  }
}

export const PRISM_HUNTER_CUES = [[(move) => move.whose === 'prismHunter', playHunter]];
