import { heroNear } from '../../coop/heroes.js';
import { onOneLevel } from '../../fighters/terrain-motion.js';
import { missionOf } from '../../stage/mission.js';

const STANDS = new Set(['idle', 'walk', 'attack']);
// ticks of waiting that send a raider past those before him: with less they do not change places
const PATIENCE = 240;

const isOnRaft = ({ gallop, stage }) => Boolean(gallop) && gallop.index === stage.zoneIndex;

// the raft has a lane of its own (sim/gallop/lane.js)
export const lineOf = (game) => (isOnRaft(game) ? undefined : missionOf(game).crew?.line);

export const sideOf = (raider, hero) => (raider.x < hero.x ? -1 : 1);
const waitedOf = ({ ai }) => Math.floor((ai.waited ?? 0) / PATIENCE);
export const farOf = (raider, hero) => Math.abs(raider.x - hero.x);

const standsWith = (game, raider, hero) => (other) =>
  other === raider ||
  (other.side === raider.side &&
    STANDS.has(other.state) &&
    !other.entering &&
    !other.airborne &&
    farOf(other, hero) < lineOf(game).reach &&
    onOneLevel(game.terrain, other, raider));

export const isAtIt = ({ hasToken, state }) => hasToken || state === 'attack';

const before = (hero) => (first, second) =>
  Number(isAtIt(second)) - Number(isAtIt(first)) ||
  Number(Boolean(first.def.ranged)) - Number(Boolean(second.def.ranged)) ||
  waitedOf(second) - waitedOf(first) ||
  farOf(first, hero) - farOf(second, hero);

export function sidesOf(game, raider) {
  const hero = heroNear(game, raider.x);
  const standing = game.fighters.filter(standsWith(game, raider, hero)).sort(before(hero));
  const isOwn = (other) => sideOf(other, hero) === sideOf(raider, hero);

  return { own: standing.filter(isOwn), other: standing.filter((one) => !isOwn(one)) };
}

export function standsFirst(game, raider, near) {
  if (!lineOf(game)) {
    return true;
  }

  const hero = heroNear(game, raider.x);
  const { own } = sidesOf(game, raider);
  const isReady = (one) => one.ai.cooldown <= 0 && !one.def.ranged && farOf(one, hero) <= near;

  return own.every(({ hasToken }) => !hasToken) && own.find(isReady) === raider;
}
