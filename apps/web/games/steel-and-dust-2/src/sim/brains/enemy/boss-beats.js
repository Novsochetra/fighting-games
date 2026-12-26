import { beatsOf, isHurried, lastIsDue, phaseOf, turnIsDue } from '../../bosses/beats.js';
import { biteFor } from '../../bosses/false-naga-bite.js';
import { restsHidden } from '../../bosses/false-naga-room.js';
import { heroNear } from '../../coop/heroes.js';
import { startMove } from '../../fighters/actions.js';
import { BOSS_MOVEMENT } from './boss-movement.js';

// a hero who crowds it between two beats is struck at about this often
const STRIKES_CLOSE = 0.4;

const isDown = ({ state }) => state === 'down' || state === 'getup';

function playDue(game, boss, kit) {
  const turn = turnIsDue(boss, kit);
  const begun = { next: 0, from: boss.hp, stoodWith: null };
  Object.assign(beatsOf(boss), begun, turn ? { turned: true } : { last: true });
  startMove(game, boss, turn ? kit.phaseTwo.opener : kit.ultimate.move);
}

function playNext(game, boss, { kit, distance }) {
  const state = beatsOf(boss);
  if (distance < kit.close.range && !state.struckClose && Math.random() < STRIKES_CLOSE) {
    Object.assign(state, { struckClose: true, stoodWith: null });
    startMove(game, boss, biteFor(game, boss, kit.close.moves));
    return;
  }

  if (restsHidden(game, boss)) {
    Object.assign(state, { swam: true, stoodWith: null });
    startMove(game, boss, 'deepGlide');
    return;
  }

  const beats = kit.beats[phaseOf(state)];
  startMove(game, boss, beats[state.next % beats.length]);
  const after = { next: state.next + 1, from: boss.hp };
  Object.assign(state, { ...after, struckClose: false, swam: false, stoodWith: null });
}

// its neck is still on the stones it rested on
const isLettingGo = ({ pool }) => Boolean(pool?.lean);

// struck as it stands there, it answers as soon as it can
const wasStruck = (boss, { stoodWith }) => boss.hp < stoodWith;

// once it has turned it is off again sooner, and it has nothing to wait for before a swim or after it
function mustWait(game, boss, kit) {
  const state = beatsOf(boss);
  const isOff = state.swam || restsHidden(game, boss);
  if (wasStruck(boss, state) || isOff || isHurried(boss, kit)) {
    return false;
  }

  return boss.ai.cooldown > (phaseOf(state) === 'calm' ? 0 : kit.phaseTwo.hurries);
}

// a boss who plays its moves in an order of their own, so that none who fight it miss a part of it
export function thinkByBeats(game, boss, { kit, distance }) {
  if (turnIsDue(boss, kit) || lastIsDue(boss, kit)) {
    playDue(game, boss, kit);
    return;
  }

  beatsOf(boss).stoodWith ??= boss.hp;
  if (mustWait(game, boss, kit) || isLettingGo(boss) || isDown(heroNear(game, boss.x))) {
    BOSS_MOVEMENT[kit.movement](boss, { game, distance });
    return;
  }

  playNext(game, boss, { kit, distance });
}
