import {
  CELLAR_CONE_MOTES,
  CELLAR_GLOW,
  HEATH_GHOSTS,
  ROAD_GLOW,
  ROOF_GLOW,
  ROOF_LAMPS,
  TERRACE_GLOW,
} from './bokor-lights.js';
import {
  CELLAR_DRIPS,
  CELLAR_STEAM,
  CISTERN_WATER,
  HEATH_STREAM,
  ROAD_PUDDLES,
  ROAD_WATER,
} from './bokor-water.js';

const HIDE_TELL = { kind: 'hideTell', plane: 'front' };

const crows = (period, y) => ({ kind: 'birds', plane: 'back', period, y });
// the fireflies' drift, painted as the fog's ghost lights, which lead the way to loot
const ghostLights = (count) => ({
  kind: 'fireflies',
  plane: 'back',
  count,
  drift: 0.3,
  top: 70,
  bottom: 160,
});

const seaGlints = (seed, top) => ({
  kind: 'glints',
  plane: 'back',
  count: 10,
  top,
  bottom: top + 4,
  drift: 0.03,
  left: 0,
  span: 170,
  seed,
});

const drips = (emitters) => ({ kind: 'trickle', plane: 'front', drift: 1, drops: true, emitters });

export const ROAD_AIR = [
  HIDE_TELL,
  ROAD_GLOW,
  ...ROAD_WATER,

  drips([
    { x: 420, y: 178, fall: 6 },
    { x: 500, y: 152, fall: 48 },
    { x: 544, y: 152, fall: 48 },
    { x: 590, y: 178, fall: 22 },
    { x: 728, y: 194, fall: 4 },
    { x: 928, y: 162, fall: 22 },
    { x: 1088, y: 154, fall: 30 },
  ]),
  ROAD_PUDDLES,
  crows(700, 40),
  seaGlints(0, 112),
  seaGlints(40, 120),
  { kind: 'smoke', plane: 'back', emitters: [{ x: 1196, y: 104 }], tileWidth: 4000, drift: 1 },
  { kind: 'motes', plane: 'back', count: 12, drift: 0.3, top: 50, bottom: 176 },
  { kind: 'leaves', plane: 'front', count: 5, drift: 1.0, wind: -0.15, fleck: true },
];

// zone 1 is the Heath: the tide follows its waves, and its beat (`period`, `hold`) only times it
// where no game is drawn
const fogTide = {
  kind: 'fogTide',
  plane: 'front',
  zone: 1,
  // the Heath's scene ends here, from its left wall, so the tide thins out before it is cut
  ends: 1302,
  waves: [
    [0, 0.34],
    [1, 0.4],
    [2, 0.5],
    [3, 0.5],
  ],
  lamps: [
    [150, 132],
    [508, 100],
    [948, 140],
    [1064, 132],
  ],
  cover: 0.4,
  period: 1500,
  hold: 600,
};

export const HEATH_AIR = [
  HIDE_TELL,
  HEATH_STREAM,
  drips([
    { x: 360, y: 156, fall: 44 },
    { x: 400, y: 156, fall: 44 },
    { x: 720, y: 140, fall: 44 },
    { x: 920, y: 140, fall: 44 },
  ]),
  fogTide,
  crows(900, 36),
  HEATH_GHOSTS,
  { kind: 'rain', plane: 'front', count: 30, speed: 2.4, length: 6, drift: 1 },
];

const rainOver = (from, to, share) => [
  {
    kind: 'rainSpan',
    plane: 'back',
    from,
    to,
    count: Math.round(60 * share),
    speed: 3,
    length: 10,
    drift: 0.5,
  },
  {
    kind: 'rainSpan',
    plane: 'front',
    from,
    to,
    count: Math.round(70 * share),
    speed: 4.2,
    length: 14,
    drift: 1.2,
  },
  { kind: 'rainSplashes', plane: 'front', from, to, count: Math.round(14 * share) },
];

const EAVE_DRIPS = [775, 778, 781].map((x) => ({ x, y: 73, fall: 87 }));

export const TERRACE_AIR = [
  HIDE_TELL,
  TERRACE_GLOW,
  ...rainOver(-300, 368, 0.4),
  ...rainOver(368, 784, 1),
  drips(EAVE_DRIPS),
  { kind: 'lightning', plane: 'back', period: 1400, strength: 0.25, top: 0, bottom: 120 },
];

export const CELLAR_AIR = [
  HIDE_TELL,
  CELLAR_GLOW,
  CELLAR_CONE_MOTES,
  CISTERN_WATER,
  ...CELLAR_STEAM,
  drips(CELLAR_DRIPS),
  { kind: 'motes', plane: 'front', count: 18, drift: 0.8, top: 40, bottom: 180 },
  // in front, or the cellar's back wall hides them
  { kind: 'bats', plane: 'front', period: 520, y: 44 },
];

export const ROOF_AIR = [
  ROOF_LAMPS,
  { kind: 'lanternArcs', plane: 'front' },
  { kind: 'fogDevils', plane: 'front' },
  ROOF_GLOW,
  { kind: 'glints', plane: 'back', count: 6, top: 14, bottom: 90, drift: 0.02, seed: 7 },
  { kind: 'bats', plane: 'back', period: 600, y: 40 },
  ghostLights(4),
  { kind: 'motes', plane: 'back', count: 10, drift: 0.2, top: 20, bottom: 120 },
];
