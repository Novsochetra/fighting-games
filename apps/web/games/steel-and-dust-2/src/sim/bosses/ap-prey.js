import { heroNear, heroesOf, inFight } from '../coop/heroes.js';

const FALLEN = new Set(['down', 'getup', 'juggle']);

export const isUp = (hero) => inFight(hero) && !FALLEN.has(hero.state);

// she keeps to the hero whose turn it is for a whole move, and to whoever is still up
export function preyOf(game, boss) {
  const { ai } = boss;
  const up = heroesOf(game).filter(isUp);
  if (!up.includes(ai.prey)) {
    ai.prey = up[0] ?? heroNear(game, boss.x);
  }

  return ai.prey;
}

export function turnToNext(game, boss) {
  const other = heroesOf(game).find((hero) => isUp(hero) && hero !== boss.ai.prey);
  boss.ai.prey = other ?? preyOf(game, boss);

  return boss.ai.prey;
}

export const sideOf = (boss, hero) => (boss.x >= hero.x ? 1 : -1);
