import { allHeroesDown } from '../coop/heroes.js';
import { startMove } from '../fighters/actions.js';
import { isFightOver } from '../stage/loot-time.js';
import { isMissionBoss } from '../stage/mission.js';

const healthShare = ({ hp, maxHp }) => hp / maxHp;

const isOff = (game) => allHeroesDown(game) || game.mode !== 'play' || isFightOver(game);

function rouse(kit, boss) {
  if (boss.duel.roused || healthShare(boss) > kit.phaseTwo.below) {
    return null;
  }

  boss.duel.roused = true;

  return kit.phaseTwo.opener;
}

function lettingGo(kit, game, boss) {
  const { duel } = boss;
  const { move, below, every } = kit.ultimate;
  const isReady =
    isMissionBoss(game, boss) && healthShare(boss) <= below && duel.time >= duel.ultimateAt;
  if (!isReady) {
    return null;
  }

  Object.assign(duel, { ultimateAt: duel.time + every, sinceRest: 0 });

  return move;
}

const shuffled = (moves) =>
  moves
    .map((move) => ({ move, order: Math.random() }))
    .sort((first, second) => first.order - second.order)
    .map(({ move }) => move);

// every move of his comes once before any comes again, and the first two of a fight are the plainest
function fromBag(kit, { duel }) {
  if (!duel.bag.length) {
    const all = kit.skills.map(({ move }) => move);
    duel.bag = duel.lastSkill
      ? shuffled(all.filter((move) => move !== duel.lastSkill))
      : [...all.slice(0, 2), ...shuffled(all.slice(2))];
  }

  duel.lastSkill = duel.bag.shift();
  duel.sinceRest++;

  return duel.roused ? (kit.phaseTwo.swaps[duel.lastSkill] ?? duel.lastSkill) : duel.lastSkill;
}

const isSkill = (kit, id) =>
  kit.skills.some(({ move }) => move === id || kit.phaseTwo.swaps[move] === id);

function wearsOut(kit, { duel }, done) {
  if (!isSkill(kit, done?.id) || duel.sinceRest < kit.restsAfter) {
    return null;
  }

  duel.sinceRest = 0;

  return kit.rest;
}

function nextMoveOf(kit, game, { boss, done }) {
  if (isOff(game)) {
    return kit.waits;
  }

  const due =
    done?.then ?? wearsOut(kit, boss, done) ?? rouse(kit, boss) ?? lettingGo(kit, game, boss);
  if (due) {
    return due;
  }

  // a breath between two moves
  return isSkill(kit, done?.id) ? kit.waits : fromBag(kit, boss);
}

// what a boss who is always in a move of his own goes over into from the one just done, by his kit
export function duelMoves(kit) {
  const nextMove = (game, boss, done) => nextMoveOf(kit, game, { boss, done });
  const playNext = (game, boss, done) => startMove(game, boss, nextMove(game, boss, done));

  return { nextMove, playNext };
}
