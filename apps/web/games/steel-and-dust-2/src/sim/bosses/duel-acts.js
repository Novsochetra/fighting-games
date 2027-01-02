import { clamp, shareOver } from '../../lib/math.js';

// what the acts of a boss who is always in a move of his own are told by: gravity-warden/, signal-tyrant/,
// pressure-king/ and siege-brute/
export const inside = ({ left, right }, x, margin) => clamp(x, left + margin, right - margin);

// whether an act comes to this beat of it on this tick, however fast he has become
export const passes = ({ last, age }, beat) => last < beat && age >= beat;

export const shareOf = ({ age }, from, to) => shareOver([from, to], age);

export const beginActs = (duel, { acts }) => {
  duel.acts = acts.map(({ at = 0, ...act }) => ({ ...act, age: -at, last: -at - 1 }));
};

// whether he is still in the move he was in: an act may put him in another
export function playActs(game, boss, { kinds, roused }) {
  const { duel, move } = boss;
  for (const act of duel.acts) {
    if (act.age >= 0 && act.age < act.over) {
      kinds[act.kind](game, boss, act);
    }

    act.last = act.age;
    act.age += duel.roused ? roused : 1;
    if (boss.move !== move) {
      return false;
    }
  }

  return true;
}

export const allOver = ({ acts }) => acts.every(({ age, over }) => age >= over);
