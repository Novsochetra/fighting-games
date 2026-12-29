import { clamp, shareOver } from '../../../lib/math.js';
import { screenEdges } from '../../fighters/arena-bounds.js';
import { makeRing } from './ring.js';

// all of the fight is on the boss himself, so it goes with him
export function startDuel(game, boss) {
  const { left, right } = screenEdges(game);
  boss.duel = {
    ...{ left, right, middle: (left + right) / 2 },
    ...{ time: 0, acts: [], bag: [], lastSkill: null, sinceRest: 0, roused: false, zeroAt: 0 },
    ...{ pose: ['idle', 0], hidden: true, sway: 0, ring: makeRing(), light: null },
  };
  beginTick(boss.duel);

  return boss.duel;
}

export const duelOf = (game, boss) => boss.duel ?? startDuel(game, boss);

// what an act of his says anew each tick, or it is not so: his signs on the floor (`marks`, `line`), the ball over
// his head, how many of his `eyes` are lit (null: every lamp of him), how amber the light is, and the weight of things
export function beginTick(duel) {
  duel.time++;
  Object.assign(duel, {
    ...{ marks: [], line: null, ball: null, burst: null },
    ...{ eyes: null, blinks: false, amber: 0, weight: 1, mood: 'calm', sways: false },
  });
}

export const inside = ({ left, right }, x, margin) => clamp(x, left + margin, right - margin);

// whether an act comes to this beat of it on this tick, however fast he has become
export const passes = ({ last, age }, beat) => last < beat && age >= beat;

export const shareOf = ({ age }, from, to) => shareOver([from, to], age);
