import { screenEdges } from '../../fighters/arena-bounds.js';

import { openFloor } from './place.js';

export { inside, passes, shareOf } from '../duel-acts.js';

// all of the fight is on the boss himself, so it goes with him
export function startDuel(game, boss) {
  const { left, right } = screenEdges(game);
  const middle = (left + right) / 2;
  boss.duel = {
    ...{ left, right, middle, open: openFloor(game.terrain, { left, right, middle }) },
    ...{ time: 0, acts: [], bag: [], lastSkill: null },
    ...{ sinceRest: 0, roused: false, ultimateAt: 0, pose: ['idle', 0], hidden: true },
    ...{ above: 0, gone: 0 },
  };
  beginTick(boss.duel);

  return boss.duel;
}

export const duelOf = (game, boss) => boss.duel ?? startDuel(game, boss);

// what an act of his says anew each tick, or it is not so: his signs on the floor (`marks`), how far he shivers and
// how much of his lamps is lit (`lit`, from his foot up; null: all of them)
export function beginTick(duel) {
  duel.time++;
  Object.assign(duel, { marks: [], shivers: 0, lit: null });
}
