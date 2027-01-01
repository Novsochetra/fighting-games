export const poses = (name, order) => order.map((i) => `${name}-${i}`);

export const EGRET_BEAT = poses('yard-flying-egret', [0, 1, 2, 3, 4, 5, 6, 7]);
export const SWALLOW_BEAT = poses('yard-swallow', [0, 1, 2, 3]);

// a small string of egrets, each a little behind the one before: [across, down, beat]
const STRING = [
  [0, 0, 0],
  [30, 9, 14],
  [57, 19, 27],
  [86, 8, 39],
  [116, 17, 6],
];

export const egretString = ({ from, to, start }) =>
  STRING.map(([dx, dy, phase]) => ({
    frames: EGRET_BEAT,
    from: [from[0] + dx, from[1] + dy],
    to: [to[0] + dx, to[1] + dy],
    speed: 0.42,
    every: 1700,
    start,
    period: 6,
    phase,
  }));

export const swallow = (from, to, start) => ({
  frames: SWALLOW_BEAT,
  from,
  to,
  speed: 1.9,
  every: 860,
  start,
  bob: 8,
  period: 4,
});

const PEACOCK_WALKS = poses('way-peacock', [4, 5, 6, 7]);
const PEACOCK_RESTS = poses('way-peacock', [0, 1, 1, 0, 3, 2, 2, 0, 3, 2]);

export const peacock = (x, foot, stalks) => ({
  x,
  foot,
  frames: PEACOCK_RESTS,
  period: 34,
  stalks: { ...stalks, frames: PEACOCK_WALKS, period: 9 },
  flees: { near: 40, frames: PEACOCK_WALKS, period: 4, vx: 1.5, vy: 0, ticks: 80 },
});

export const PEACOCK_FX = [...new Set([...PEACOCK_RESTS, ...PEACOCK_WALKS])];
