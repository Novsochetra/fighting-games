import { clamp, shareOver } from '../../../lib/math.js';
import { screenEdges } from '../../fighters/arena-bounds.js';
import { freshMirrors } from './mirrors.js';

// all of the fight is on the boss himself, so it goes with him. `shipLight` (how bright the lamps of his ship are, 0 to
// 1) and `stars` (how far the first stars have come out at his end) are for the scene round him to read
export function startDuel(game, boss) {
  boss.duel = {
    ...{ time: 0, acts: [], bag: [], lastSkill: null, sinceRest: 0, roused: false, pace: 1 },
    ...{ pose: ['asleep', 0], above: 0, gone: 0, mirrors: freshMirrors(), shakes: false },
    ...{ cageAt: 0, cracked: null, returned: null, shipLight: 0, stars: 0 },
  };
  beginTick(game, boss.duel);

  return boss.duel;
}

export const duelOf = (game, boss) => boss.duel ?? startDuel(game, boss);

// what an act of his says anew each tick, or it is not so: his marks on the floor, his light (`light`), the crystals of
// his cage, where his mirrors are sent, and how far the crystal behind him is open
export function beginTick(game, duel) {
  const { left, right } = screenEdges(game);
  duel.time++;
  Object.assign(duel, { left, right, middle: (left + right) / 2 });
  Object.assign(duel, { marks: [], light: null, cage: null, sent: [], lines: null });
  Object.assign(duel, { blaze: 0, isOpen: false });
}

export const inside = ({ left, right }, x, margin) => clamp(x, left + margin, right - margin);

// whether an act comes to this beat of it on this tick, however fast he has become
export const passes = ({ last, age }, beat) => last < beat && age >= beat;

export const shareOf = ({ age }, from, to) => shareOver([from, to], age);
