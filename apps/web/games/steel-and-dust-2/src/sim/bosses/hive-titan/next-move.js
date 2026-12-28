import { BOSS_KITS } from '../../../data/enemies/boss-kits/index.js';
import { startMove } from '../../fighters/actions.js';
import { allHeroesDown } from '../../coop/heroes.js';
import { isMissionBoss } from '../../stage/mission.js';
import { isFightOver } from '../../stage/loot-time.js';

const WAITS = 'hiveTitanDrift';

const healthShare = ({ hp, maxHp }) => hp / maxHp;

const isOff = (game) => allHeroesDown(game) || game.mode !== 'play' || isFightOver(game);

function rouse(boss, { phaseTwo }) {
  if (boss.duel.roused || healthShare(boss) > phaseTwo.below) {
    return null;
  }

  boss.duel.roused = true;

  return phaseTwo.opener;
}

function lastRing(game, boss, { ultimate }) {
  const { duel } = boss;
  const ready =
    isMissionBoss(game, boss) &&
    healthShare(boss) <= ultimate.below &&
    duel.time >= (duel.ringsAt ?? 0);
  if (!ready) {
    return null;
  }

  duel.ringsAt = duel.time + ultimate.every;

  return ultimate.move;
}

// every move of his comes once before any comes again, in an order of its own each round, and the first two
// of a fight are the plainest
function fromBag({ duel }, { skills, phaseTwo }) {
  if (!duel.bag.length) {
    const rest = skills.map(({ move }) => move).filter((move) => move !== duel.lastSkill);
    duel.bag = duel.lastSkill ? shuffled(rest) : [skills[0].move, skills[1].move];
  }

  duel.lastSkill = duel.bag.shift();

  return duel.roused ? (phaseTwo.swaps[duel.lastSkill] ?? duel.lastSkill) : duel.lastSkill;
}

const shuffled = (moves) =>
  moves
    .map((move) => ({ move, order: Math.random() }))
    .sort((first, second) => first.order - second.order)
    .map(({ move }) => move);

// a breath between two moves; but his hands hang high all through his roar, so a blow follows it at once
const waitsAfter = (done, { phaseTwo }) => done && done.id !== WAITS && done.id !== phaseTwo.opener;

export function nextMove(game, boss, done) {
  if (isOff(game)) {
    return WAITS;
  }

  if (done?.then) {
    return done.then;
  }

  const kit = BOSS_KITS[boss.kind];
  const great = rouse(boss, kit) ?? lastRing(game, boss, kit);
  if (great) {
    return great;
  }

  return waitsAfter(done, kit) ? WAITS : fromBag(boss, kit);
}

export const playNext = (game, boss, done) => startMove(game, boss, nextMove(game, boss, done));
