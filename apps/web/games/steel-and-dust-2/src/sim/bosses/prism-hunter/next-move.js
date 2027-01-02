import { PRISM_HUNTER_KIT as KIT } from '../../../data/enemies/boss-kits/prism-hunter.js';
import { allHeroesDown } from '../../coop/heroes.js';
import { startMove } from '../../fighters/actions.js';
import { isMissionBoss } from '../../stage/mission.js';
import { isFightOver } from '../../stage/loot-time.js';
import { isFound } from './rise.js';

const healthShare = ({ hp, maxHp }) => hp / maxHp;

const isOff = (game) => allHeroesDown(game) || game.mode !== 'play' || isFightOver(game);

function rouse(boss) {
  const { duel } = boss;
  if (duel.roused || healthShare(boss) > KIT.phaseTwo.below) {
    return null;
  }

  Object.assign(duel, { roused: true, pace: KIT.phaseTwo.pace });

  return KIT.phaseTwo.opener;
}

function cageDue(game, boss) {
  const { duel } = boss;
  const { move, below, every } = KIT.ultimate;
  if (!isMissionBoss(game, boss) || healthShare(boss) > below || duel.time < duel.cageAt) {
    return null;
  }

  Object.assign(duel, { cageAt: duel.time + every, sinceRest: 0 });

  return move;
}

const shuffled = (moves) =>
  moves
    .map((move) => ({ move, order: Math.random() }))
    .sort((first, second) => first.order - second.order)
    .map(({ move }) => move);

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

function coolsDown({ duel }, done) {
  if (!isSkill(done?.id) || duel.sinceRest < KIT.restsAfter) {
    return null;
  }

  duel.sinceRest = 0;

  return KIT.rest;
}

export function nextMove(game, boss, done) {
  if (done.id === KIT.greeting) {
    return isFound(game, boss) ? KIT.rises : KIT.greeting;
  }

  if (isOff(game)) {
    return KIT.waits;
  }

  const due = done.then ?? coolsDown(boss, done) ?? rouse(boss) ?? cageDue(game, boss);

  return due ?? (isSkill(done.id) ? KIT.waits : fromBag(boss));
}

export const playNext = (game, boss, done) => startMove(game, boss, nextMove(game, boss, done));
