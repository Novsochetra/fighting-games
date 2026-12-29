import { GRAVITY_WARDEN_KIT as KIT } from '../../../data/enemies/boss-kits/gravity-warden.js';
import { allHeroesDown } from '../../coop/heroes.js';
import { startMove } from '../../fighters/actions.js';
import { isMissionBoss } from '../../stage/mission.js';
import { isFightOver } from '../../stage/loot-time.js';

const healthShare = ({ hp, maxHp }) => hp / maxHp;

const isOff = (game) => allHeroesDown(game) || game.mode !== 'play' || isFightOver(game);

function rouse(boss) {
  if (boss.duel.roused || healthShare(boss) > KIT.phaseTwo.below) {
    return null;
  }

  boss.duel.roused = true;

  return KIT.phaseTwo.opener;
}

function lettingGo(game, boss) {
  const { duel } = boss;
  const { move, below, every } = KIT.ultimate;
  const isReady =
    isMissionBoss(game, boss) && healthShare(boss) <= below && duel.time >= duel.zeroAt;
  if (!isReady) {
    return null;
  }

  Object.assign(duel, { zeroAt: duel.time + every, sinceRest: 0 });

  return move;
}

const shuffled = (moves) =>
  moves
    .map((move) => ({ move, order: Math.random() }))
    .sort((first, second) => first.order - second.order)
    .map(({ move }) => move);

// every move of his comes once before any comes again, and the first two of a fight are the plainest
function fromBag({ duel }) {
  if (!duel.bag.length) {
    const all = KIT.skills.map(({ move }) => move);
    duel.bag = duel.lastSkill
      ? shuffled(all.filter((move) => move !== duel.lastSkill))
      : [...all.slice(0, 2), ...shuffled(all.slice(2))];
  }

  duel.lastSkill = duel.bag.shift();
  duel.sinceRest++;

  return duel.roused ? (KIT.phaseTwo.swaps[duel.lastSkill] ?? duel.lastSkill) : duel.lastSkill;
}

const isSkill = (id) =>
  KIT.skills.some(({ move }) => move === id || KIT.phaseTwo.swaps[move] === id);

function burnsOut({ duel }, done) {
  if (!isSkill(done?.id) || duel.sinceRest < KIT.restsAfter) {
    return null;
  }

  duel.sinceRest = 0;

  return KIT.rest;
}

export function nextMove(game, boss, done) {
  if (isOff(game)) {
    return KIT.waits;
  }

  const due = done?.then ?? burnsOut(boss, done) ?? rouse(boss) ?? lettingGo(game, boss);
  if (due) {
    return due;
  }

  // a breath between two moves
  return isSkill(done?.id) ? KIT.waits : fromBag(boss);
}

export const playNext = (game, boss, done) => startMove(game, boss, nextMove(game, boss, done));
