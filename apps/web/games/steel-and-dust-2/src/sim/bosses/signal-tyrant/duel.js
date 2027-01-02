import { screenEdges } from '../../fighters/arena-bounds.js';
import { missionOf } from '../../stage/mission.js';
import { ownSlab } from './slab.js';

export { inside, passes, shareOf } from '../duel-acts.js';

// all of the fight is on the boss himself, so it goes with him
export function startDuel(game, boss) {
  const { left, right } = screenEdges(game);
  const places = missionOf(game).zones.find(({ signal }) => signal).signal;
  boss.duel = {
    ...{ left, right, middle: (places.slab.from + places.slab.to) / 2, places },
    ...{ time: 0, acts: [], bag: [], lastSkill: null, sinceRest: 0, roused: false, ultimateAt: 0 },
    ...{ pose: ['idle', 0], hidden: true, above: 0, gone: 0, slab: ownSlab(game, places) },
    ...{ digTime: 0, surge: null, crown: 0, masts: 0, silent: false, eyes: 0 },
  };
  beginTick(boss.duel);

  return boss.duel;
}

export const duelOf = (game, boss) => boss.duel ?? startDuel(game, boss);

// what an act of his says anew each tick, or it is not so: his signs on the floor (`marks`), the way of his shot
// (`line`), how many coils of his cannon are lit, the threads from his claw, the column he comes in, and how much
// of his lamps is lit (`lit`, from his foot up; null: all of them)
export function beginTick(duel) {
  duel.time++;
  Object.assign(duel, {
    ...{ marks: [], line: null, coils: 0, threads: null, column: null, fan: 0 },
    ...{ lit: null, roar: 0, steams: false },
  });
}
