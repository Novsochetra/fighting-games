import { findLast } from '../../lib/lists.js';

// the timelines its moves are written in (data/enemies/moves/false-naga-moves.js), as plain sums

export const smooth = (share) => share * share * (3 - 2 * share);

export const shareOf = ({ from, until }, time) =>
  Math.min(1, Math.max(0, (time - from) / (until - from)));

export function depthAt(marks, time) {
  const next = marks.findIndex(([at]) => at > time);
  if (next < 0) {
    return marks[marks.length - 1][1];
  }

  const [from, depth] = marks[next - 1];
  const [until, goal] = marks[next];

  return Math.round(depth + (goal - depth) * smooth(shareOf({ from, until }, time)));
}

// under the water it starts off at speed the way it is headed, and comes to rest where it is going
const STARTS_OFF = 90;

export function swumTo({ from, to, heading }, share) {
  const left = Math.min(1, share);
  const off = heading * STARTS_OFF * left * (1 - left) ** 2;

  return from + (to - from) * smooth(left) + off;
}

// how wide, where a move does not say, and how deep the long shape goes round
const ROUND = { wide: 24, deep: 1 };

export function circleAt(circles, time) {
  const angle = shareOf(circles, time) * circles.times * Math.PI * 2;
  const { wide = ROUND.wide, astern = wide } = circles;
  const round = Math.sin(angle);

  return {
    aside: round * (round > 0 ? wide : astern),
    down: (1 - Math.cos(angle)) * ROUND.deep,
    turned: Math.cos(angle) < 0,
  };
}

// what a list of [tick, strip, frame] shows on tick `time`, as [strip, frame]
export function shownAt(marks, time) {
  const [, strip, frame] = findLast(marks, ([at]) => at <= time);

  return [strip, frame];
}
