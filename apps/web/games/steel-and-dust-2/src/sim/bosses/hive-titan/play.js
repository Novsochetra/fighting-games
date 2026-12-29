import { HIVE_TITAN_KIT } from '../../../data/enemies/boss-kits/hive-titan.js';
import { moveLength } from '../../../data/moves/define-move.js';
import { playBreath } from './breath.js';
import { playClap } from './clap.js';
import { duelOf } from './duel.js';
import { updateGongs } from './gongs.js';
import { moveParts, poseParts } from './hover.js';
import { playNext } from './next-move.js';
import { playPalm } from './palm.js';
import { markStruck, placeParts } from './parts.js';
import { playLie, playStun, playTired } from './rest.js';
import { playRings } from './rings.js';
import { playRise, playWrath } from './rise.js';
import { playStones } from './stones.js';
import { playSweep } from './sweep.js';
import { heroNear } from '../../coop/heroes.js';

const both = ({ hands }) => hands;
const none = () => [];
const itsHand = (_duel, { hand }) => [hand];

const ACTS = {
  palm: { play: playPalm, holds: itsHand },
  sweep: { play: playSweep, holds: itsHand },
  clap: { play: playClap, holds: both },
  breath: { play: playBreath, holds: both },
  stones: { play: playStones, holds: none },
  rings: { play: playRings, holds: none },
  rise: { play: playRise, holds: both },
  wrath: { play: playWrath, holds: none },
  lie: { play: playLie, holds: none },
  tired: { play: playTired, holds: both },
  stun: { play: playStun, holds: both },
  drift: { play: () => {}, holds: none },
};
const ROUSED = HIVE_TITAN_KIT.phaseTwo.pace;

const distance = (hand, x) => Math.abs(hand.x - x);

function handFor(game, duel, { which }) {
  const { x } = heroNear(game, duel.face.x);
  const [near, far] = [...duel.hands].sort(
    (first, second) => distance(first, x) - distance(second, x),
  );
  if (which === 'other') {
    const used = duel.acts.map(({ hand }) => hand);

    return duel.hands.find((hand) => !used.includes(hand)) ?? far;
  }

  return which === 'near' ? near : far;
}

function beginActs(duel, { acts, rests }) {
  duel.acts = acts.map(({ at = 0, ...act }) => ({ ...act, age: -at, last: -at - 1 }));
  if (!rests) {
    duel.struck = [];
  }
}

function playAct(game, duel, act) {
  if (act.which && act.age >= 0) {
    act.hand ??= handFor(game, duel, act);
  }

  const { play, holds } = ACTS[act.kind];
  const running = act.age >= 0 && act.age < act.over;
  if (running) {
    play(game, duel, act);
  }

  act.last = act.age;
  act.age += duel.roused ? ROUSED : 1;

  return running ? holds(duel, act) : [];
}

function beginTick(duel) {
  duel.time++;
  Object.assign(duel, {
    want: { ...duel.home },
    look: duel.roused ? 'wrath' : 'calm',
    offers: false,
    comes: false,
    carried: false,
  });
}

const allOver = ({ acts }) => acts.every(({ age, over }) => age >= over);

function playHiveTitan(game, boss, move, time) {
  const duel = duelOf(game, boss);
  if (time === 0) {
    beginActs(duel, move);
  }

  beginTick(duel);
  markStruck(game, boss);

  const held = duel.acts.flatMap((act) => playAct(game, duel, act));
  moveParts(game, duel, held);
  poseParts(duel);
  placeParts(game, boss);

  updateGongs(game, boss);
  if (boss.move === move && (allOver(duel) || time >= moveLength(move) - 1)) {
    playNext(game, boss, move);
  }
}

export const HIVE_TITAN_CUES = [[(move) => move.whose === 'hiveTitan', playHiveTitan]];
