import { SIEGE_BRUTE_KIT } from '../../../data/enemies/boss-kits/siege-brute.js';
import { moveLength } from '../../../data/moves/define-move.js';
import { allOver, beginActs, playActs } from '../duel-acts.js';
import { playBombs } from './bombs.js';
import { playCharge } from './charge.js';
import { playCrush } from './crush.js';
import { beginTick, duelOf } from './duel.js';
import { playGun } from './gun.js';
import { playHammer } from './hammer.js';
import { playNext } from './next-move.js';
import { playRest } from './rest.js';
import { playRise } from './rise.js';
import { playStand } from './stand.js';
import { playWrath } from './wrath.js';

const ACTS = {
  rise: playRise,
  stand: playStand,
  hammer: playHammer,
  gun: playGun,
  charge: playCharge,
  bombs: playBombs,
  crush: playCrush,
  rest: playRest,
  wrath: playWrath,
};
const PLAYED = { kinds: ACTS, roused: SIEGE_BRUTE_KIT.phaseTwo.pace };

function playSiegeBrute(game, boss, move, time) {
  const duel = duelOf(game, boss);
  if (time === 0) {
    beginActs(duel, move);
    duel.above = 0;
  }

  beginTick(duel);
  const isStillInIt = playActs(game, boss, PLAYED);
  if (isStillInIt && (allOver(duel) || time >= moveLength(move) - 1)) {
    playNext(game, boss, move);
  }
}

export const SIEGE_BRUTE_CUES = [[(move) => move.whose === 'siegeBrute', playSiegeBrute]];
