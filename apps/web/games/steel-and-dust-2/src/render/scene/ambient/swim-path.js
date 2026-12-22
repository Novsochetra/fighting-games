import { wrapX } from './motion.js';
import { trailAt } from './sea-trails.js';

function pacing({ from, to, speed, rest = 0 }, tick) {
  const length = Math.abs(to - from);
  const leg = length / speed;
  const phase = wrapX(tick, (leg + rest) * 2);
  const isBack = phase >= leg + rest;
  const travelled = Math.min(length, (isBack ? phase - leg - rest : phase) * speed);
  const direction = Math.sign(to - from) * (isBack ? -1 : 1);
  const x = (isBack ? to : from) + direction * travelled;

  return { x, direction, moves: travelled < length, shown: 1 };
}

// across once every `every` ticks, or again as soon as it is over, fading in and out over `fade` px
function crossing({ fade = 12, ...swimmer }, tick) {
  const length = Math.abs(swimmer.to - swimmer.from);
  const every = swimmer.every ?? Math.max(1, Math.ceil(length / swimmer.speed));
  const at = trailAt({ ...swimmer, start: 0, every }, tick);
  if (!at) {
    return null;
  }

  const travelled = at.share * length;
  const shown = fade ? Math.min(1, travelled / fade, (length - travelled) / fade) : 1;

  return { x: at.x, direction: at.flip ? -1 : 1, moves: true, shown };
}

// where a swimmer is on a tick, which way it heads and how much of it shows: it paces between its
// ends (`paces`), or crosses from one to the other; null while it is away
export function swimAt(swimmer, tick) {
  const at = tick - (swimmer.start ?? 0);

  return swimmer.paces ? pacing(swimmer, at) : crossing(swimmer, at);
}

// one that keeps `behind` px after its leader sets off that much later; where the leader turns at
// its ends, it waits short of them till the leader has come back past it, so a brood never piles up
export function followerOf(leader, { behind, ...own }) {
  const { from, to, speed, rest = 0, start = 0 } = leader;
  const lag = behind / speed;
  const swimmer = { ...leader, ...own, followers: undefined };
  if (!leader.paces) {
    return { ...swimmer, start: start + lag };
  }

  const inward = Math.sign(to - from) * behind;
  const ends = { from: from + inward, to: to - inward };

  return { ...swimmer, ...ends, rest: rest + lag * 2, start: start + lag * 2 };
}
