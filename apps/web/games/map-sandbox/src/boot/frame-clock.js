// a long stall (a background tab) catches up a few ticks rather than fast-forwarding the hero
const MOST_OWED = 5;

export function createClock(now) {
  return { last: now, owed: 0 };
}

export function ticksDue(clock, now, tickMs) {
  clock.owed = Math.min(clock.owed + (now - clock.last) / tickMs, MOST_OWED);
  clock.last = now;

  const ticks = Math.floor(clock.owed);
  clock.owed -= ticks;

  return ticks;
}
