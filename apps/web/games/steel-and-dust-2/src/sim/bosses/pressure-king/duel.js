import { screenEdges } from '../../fighters/arena-bounds.js';

// all of the fight is on the boss himself, so it goes with him
export function startDuel(game, boss) {
  const { left, right } = screenEdges(game);
  boss.duel = {
    ...{ left, right, middle: (left + right) / 2, time: 0, acts: [] },
    ...{ bag: [], lastSkill: null, wanted: null, goes: null, roused: false, floodAt: 0 },
    ...{ pose: ['asleep', 0], loose: [], pilot: null },
  };
  beginTick(boss.duel);

  return boss.duel;
}

// the left end of the dock he fights on, and its floor: where the paintings of its hot floor lie
export const dockOf = ({ y, duel }) => ({ left: duel.left, floor: y });

export const duelOf = (game, boss) => boss.duel ?? startDuel(game, boss);

// what an act of his says anew each tick, or it is not so: his sign on the floor (`mark`) or through the air (`line`),
// how far he is drawn off his feet (`aside`, `up`), which of his lamps are lit, how bright they burn and how white, and
// whether his window stands open, how hard his drill spins and his valves steam, and how dark it is round him
export function beginTick(duel) {
  duel.time++;
  Object.assign(duel, {
    ...{ mark: null, line: null, run: null, aside: 0, up: 0 },
    ...{ lamps: 'all', burns: 0, white: 0, isOpen: false, spins: 0, steams: 0, dims: 0 },
  });
}
