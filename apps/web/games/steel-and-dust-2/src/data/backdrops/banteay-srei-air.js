import {
  BURN_GLOW,
  COURT_GLOW,
  MOAT_GLOW,
  TERRACE_GLOW,
  WALL_GLOW,
} from './banteay-srei-lights.js';

const HIDE_TELL = { kind: 'hideTell', plane: 'front' };

// the morning air blows from the sun, on the right, so the sparks drift left
const sparks = (count, top, bottom) => ({
  kind: 'ash',
  color: 'embers',
  plane: 'front',
  count,
  drift: 1,
  wind: -0.25,
  top,
  bottom,
});

const ash = (count, plane = 'back') => ({ kind: 'ash', plane, count, drift: 0.6, wind: -0.15 });

const shimmer = (xs, y) => ({
  kind: 'shimmer',
  plane: 'front',
  drift: 1,
  height: 40,
  width: 40,
  emitters: xs.map((x) => ({ x, y })),
});

export const MOAT_AIR = [
  { kind: 'glints', plane: 'back', count: 8, top: 176, bottom: 200, drift: 0.2, seed: 3 },
  { kind: 'bats', plane: 'back', period: 640, y: 64 },
  { kind: 'birds', plane: 'back', period: 520, y: 40 },
  { kind: 'fireflies', plane: 'front', count: 7, drift: 1.1, top: 120, bottom: 176 },
  MOAT_GLOW,
  HIDE_TELL,
];

export const WALL_AIR = [
  { kind: 'motes', plane: 'back', count: 12, drift: 0.4, top: 40, bottom: 170 },
  { kind: 'birds', plane: 'back', period: 420, y: 30 },
  { kind: 'bats', plane: 'back', period: 700, y: 54 },
  ash(8),
  WALL_GLOW,
  HIDE_TELL,
];

export const BURN_AIR = [
  {
    kind: 'smoke',
    plane: 'back',
    emitters: [{ x: 640, y: 150 }],
    tileWidth: 4000,
    drift: 1,
    lean: -0.4,
  },
  ash(22),
  sparks(26, 60, 190),
  shimmer([500, 600, 680], 178),
  BURN_GLOW,
  HIDE_TELL,
];

export const TERRACE_AIR = [
  { kind: 'motes', plane: 'back', count: 14, drift: 0.5, top: 50, bottom: 176 },
  { kind: 'butterflies', plane: 'back', count: 4, top: 120, bottom: 170, drift: 0.6 },
  { kind: 'birds', plane: 'back', period: 380, y: 34 },
  { kind: 'leaves', plane: 'front', count: 8, drift: 1.1, wind: -0.2, fleck: true },
  TERRACE_GLOW,
  HIDE_TELL,
];

export const COURT_AIR = [
  { kind: 'motes', plane: 'back', count: 12, drift: 0.3, top: 40, bottom: 176 },
  { kind: 'birds', plane: 'back', period: 300, y: 44 },
  ash(10),
  sparks(10, 120, 190),
  COURT_GLOW,
  HIDE_TELL,
];

const COURT_DAYLIGHT = {
  kind: 'lightSprites',
  plane: 'back',
  lights: [{ name: 'day-wash', x: 190, y: 0, alpha: 0.42, flicker: 0.02 }],
};

export const COURT_AFTER = [
  COURT_DAYLIGHT,
  { kind: 'birds', plane: 'back', period: 200, y: 36 },
  { kind: 'leaves', plane: 'front', count: 12, drift: 1, wind: -0.15, fleck: true },
];
