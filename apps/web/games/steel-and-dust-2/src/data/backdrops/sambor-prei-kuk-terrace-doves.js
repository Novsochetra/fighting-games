const BEAT = ['dove-fly-0', 'dove-fly-1', 'dove-fly-2', 'dove-fly-1'];

// each starts its beat at a frame of its own and keeps its own pace, so no two that fly together flap
// as one
function beatOf(start) {
  const first = Math.floor(start / 7) % BEAT.length;

  return { frames: [...BEAT.slice(first), ...BEAT.slice(0, first)], period: 6 + (start % 3) };
}

// doves crossing the noon sky over the Lion Terrace in twos and threes, painted, never glyphs
export const dove = (from, to, y, { start, speed = 1.1, every = 900 }) => ({
  sprite: 'dove-fly-0',
  ...beatOf(start),
  blend: 'source-over',
  solid: true,
  every,
  from,
  to,
  y,
  start,
  speed,
});

export const TERRACE_DOVES = {
  kind: 'seaTrails',
  plane: 'back',
  color: 'bird',
  trails: [
    dove(420, -40, 46, { start: 120, speed: 0.8, every: 1100 }),
    dove(440, -40, 54, { start: 140, speed: 0.8, every: 1100 }),
    dove(-40, 420, 34, { start: 640, speed: 0.9, every: 1100 }),
  ],
};
