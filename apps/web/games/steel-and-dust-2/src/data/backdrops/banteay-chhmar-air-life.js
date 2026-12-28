import { DOVE, EGRET, seq } from './banteay-chhmar-air-make.js';

const MYNA_FLIGHT = seq('dress/myna-flight', 8);
const [MYNA, PECKS, LOOKS] = seq('dress/myna', 3);
const [DOVE_SITS, DOVE_BOWS] = seq('dress/br-dove', 2);

export const myna = (x, foot, phase = 0) => ({
  x,
  foot,
  phase,
  frames: [MYNA, MYNA, PECKS, MYNA, LOOKS, MYNA, PECKS, PECKS],
  period: 22,
  flees: { near: 60, frames: MYNA_FLIGHT, period: 4, vx: 1.6, vy: 1.1 },
});

export const dove = (x, foot, phase = 0) => ({
  x,
  foot,
  phase,
  frames: [DOVE_SITS, DOVE_SITS, DOVE_BOWS, DOVE_SITS, DOVE_BOWS],
  period: 26,
  flees: { near: 64, frames: DOVE, period: 3, vx: 1.9, vy: 1.3 },
});

export const frog = (x, foot, phase = 0) => ({
  x,
  foot,
  phase,
  frames: seq('dress/br-frog', 4),
  period: 16,
  flees: {
    near: 40,
    frames: ['bc-frog-leap-0', 'bc-frog-leap-0', 'bc-frog-leap-1'],
    period: 8,
    vx: 1.2,
    vy: 2.4,
    gravity: 0.16,
    drop: 14,
    ticks: 50,
  },
});

// an egret that stalks to and fro between `from` and `to`, standing and fishing at each end; `sink`
// of its legs are under water
export const stalker = ([from, to], foot, extra = {}) => ({
  x: from,
  foot,
  frames: ['bc-egret-stand-0', 'bc-egret-stand-2', 'bc-egret-stand-0', 'bc-egret-stand-1'],
  period: 46,
  stalks: { from, to, speed: 0.2, rest: 180, frames: seq('bc-egret-step', 4), period: 12 },
  flees: { near: 84, frames: EGRET, period: 4, vx: 1.5, vy: 1.1, ticks: 170 },
  ...extra,
});

export const butterfly = (kind, [x, y], extra = {}) => ({
  x,
  y,
  reach: [22, 11],
  leg: 48,
  hover: 0.25,
  weave: 3,
  rests: 6,
  frames: seq(`bc-fly-${kind}`, 4),
  shut: [`bc-fly-${kind}-2`, `bc-fly-${kind}-2`, `bc-fly-${kind}-1`],
  period: 4,
  ...extra,
});

export const dragonfly = (kind, [x, y], extra = {}) => ({
  x,
  y,
  reach: [34, 9],
  leg: 74,
  hover: 0.62,
  frames: seq(`bc-dragon-${kind}`, 2),
  period: 2,
  ...extra,
});

export const moth = (x, y, extra = {}) => ({
  x,
  y,
  reach: [11, 8],
  leg: 22,
  weave: 2,
  frames: seq('bc-moth', 2),
  period: 5,
  ...extra,
});

export const leaf = (kind, [x, y], extra = {}) => ({
  x,
  y,
  floor: 184,
  every: 430,
  speed: 0.34,
  spread: 40,
  sway: 7,
  drift: -0.16,
  lies: 90,
  frames: seq(`bc-leaf-${kind}`, 5),
  period: 9,
  ...extra,
});

// a fish clears the water once in a while: `rest` pictures of nothing between its leaps
export const leaping = (x, row, { rest = 40, phase = 0 } = {}) => ({
  frames: [...seq('bc-fish-leap', 8), ...Array(rest).fill('bc-none')],
  period: 5,
  phase,
  x,
  foot: row,
});
