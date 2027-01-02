import { PRESSURE_KING_KIT as KIT } from '../../../data/enemies/boss-kits/pressure-king.js';
import { allHeroesDown } from '../../coop/heroes.js';
import { startMove } from '../../fighters/actions.js';
import { isMissionBoss } from '../../stage/mission.js';
import { isFightOver } from '../../stage/loot-time.js';
import { ledgesOf, placeFor } from './place.js';

const healthShare = ({ hp, maxHp }) => hp / maxHp;

const isOff = (game) => allHeroesDown(game) || game.mode !== 'play' || isFightOver(game);

function rouse(boss) {
  if (boss.duel.roused || healthShare(boss) > KIT.phaseTwo.below) {
    return null;
  }

  boss.duel.roused = true;

  return KIT.phaseTwo.opener;
}

const isFairHere = (game, { duel }, { needsLedge }) =>
  !needsLedge || ledgesOf(game, duel).length > 0;

function lettingGo(game, boss) {
  const { duel } = boss;
  const { ultimate } = KIT;
  const isReady =
    isMissionBoss(game, boss) &&
    healthShare(boss) <= ultimate.below &&
    duel.time >= duel.floodAt &&
    isFairHere(game, boss, ultimate);
  if (!isReady) {
    return null;
  }

  duel.floodAt = duel.time + ultimate.every;

  return ultimate.move;
}

const shuffled = (moves) =>
  moves
    .map((move) => ({ move, order: Math.random() }))
    .sort((first, second) => first.order - second.order)
    .map(({ move }) => move);

// every move of his comes once before any comes again, and the first two of a fight are always the same
function fromBag(game, boss) {
  const { duel } = boss;
  if (!duel.bag.length) {
    const all = KIT.skills.filter((skill) => isFairHere(game, boss, skill)).map(({ move }) => move);
    duel.bag = duel.lastSkill
      ? shuffled(all.filter((move) => move !== duel.lastSkill))
      : [...all.slice(0, 2), ...shuffled(all.slice(2))];
  }

  duel.lastSkill = duel.bag.shift();

  return duel.roused ? (KIT.phaseTwo.swaps[duel.lastSkill] ?? duel.lastSkill) : duel.lastSkill;
}

function goInto(game, boss, wanted) {
  const { duel } = boss;
  duel.goes ??= placeFor(game, boss, wanted);
  duel.wanted = wanted;
  if (duel.goes.facing !== boss.facing) {
    return KIT.turns;
  }

  if (Math.abs(duel.goes.x - boss.x) > 1) {
    return KIT.walks;
  }

  Object.assign(duel, { wanted: null, goes: null });

  return wanted;
}

const ON_THE_WAY = new Set([KIT.waits, KIT.turns, KIT.walks]);

export function nextMove(game, boss, done) {
  const { duel } = boss;
  if (isOff(game)) {
    Object.assign(duel, { wanted: null, goes: null });

    return KIT.waits;
  }

  if (done?.then) {
    return done.then;
  }

  if (duel.wanted) {
    return goInto(game, boss, duel.wanted);
  }

  const due = rouse(boss);
  if (due) {
    return due;
  }

  // a breath after everything he does
  return ON_THE_WAY.has(done?.id)
    ? goInto(game, boss, lettingGo(game, boss) ?? fromBag(game, boss))
    : KIT.waits;
}

export const playNext = (game, boss, done) => startMove(game, boss, nextMove(game, boss, done));
