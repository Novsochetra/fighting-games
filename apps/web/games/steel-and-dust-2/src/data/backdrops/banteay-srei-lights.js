export const BANTEAY_SREI_FX = [
  'halo-fire',
  'halo-torch',
  'halo-lamp',
  'pool-fire',
  'pool-torch',
  'wash-torch',
  'halo-sun',
  ...[0, 3, 5, 6, 7].map((piece) => `embers-${piece}`),
  'shaft-dawn-96',
  'shaft-dawn-140',
  'window-fire',
  ...[0, 1, 2, 3].map((frame) => `rays-${frame}`),
  'sun-fan',
  'day-wash',
  'shaft-red',
];

const torch = (x, floor) => [
  { name: 'wash-torch', x, y: floor - 62, alpha: 0.7, flicker: 0.18 },
  { name: 'halo-torch', x, y: floor - 65, alpha: 0.85, flicker: 0.2 },
  { name: 'pool-torch', x, y: floor - 6, alpha: 0.8, flicker: 0.15 },
];

const basket = (x, floor) => [
  { name: 'wash-torch', x, y: floor - 56, alpha: 0.75, flicker: 0.18 },
  { name: 'halo-fire', x, y: floor - 64, alpha: 0.85, flicker: 0.2 },
  { name: 'pool-fire', x, y: floor - 7, alpha: 0.8, flicker: 0.15 },
  { name: 'embers-6', x: x + 2, y: floor - 58, alpha: 0.8, flicker: 0.4 },
];

const sparks = (x, floor) => ({ name: 'embers-3', x, y: floor - 90, alpha: 0.7, flicker: 0.45 });

const embers = (x, floor) => ({ name: 'embers-5', x, y: floor - 6, alpha: 0.9, flicker: 0.5 });

const dawn = (x, floor, tall = false) => ({
  name: tall ? 'shaft-dawn-140' : 'shaft-dawn-96',
  x,
  y: floor - (tall ? 136 : 92),
  alpha: 0.6,
  flicker: 0.16,
});

const lamp = (x, y, alpha = 0.7) => ({ name: 'halo-lamp', x, y: y - 11, alpha });

const pool = (x, floor, alpha = 0.6) => ({
  name: 'pool-torch',
  x,
  y: floor - 4,
  width: 40,
  height: 8,
  alpha,
  flicker: 0.15,
});

// x is an offset from the zone's left wall
const glow = (lights) => ({ kind: 'lightSprites', plane: 'front', lights, ride: false });

const ROAD = 184;
const at = (rise) => ROAD - rise;

export const MOAT_GLOW = glow([
  lamp(-70, at(0) - 3),
  ...torch(320, at(16)),
  ...torch(548, at(16)),
  ...torch(820, at(16)),
  ...torch(990, at(32)),
  ...torch(1132, at(32)),
  lamp(470, at(16) - 14, 0.8),
  pool(-70, at(0)),
  pool(336, at(16)),
  pool(470, at(16), 0.8),
  dawn(1070, at(32)),
]);

export const WALL_GLOW = glow([
  ...torch(60, at(32)),
  { name: 'shaft-red', x: 66, y: at(16) - 114, alpha: 0.85, flicker: 0.16 },
  ...torch(252, at(16)),
  // the wall-walk's brazier, small and low: the zone's sun is on the right
  { name: 'halo-torch', x: 560, y: at(80) - 62, alpha: 0.55, flicker: 0.2 },
  { name: 'pool-torch', x: 560, y: at(80) - 6, alpha: 0.6, flicker: 0.15 },
  lamp(430, at(80) + 40, 0.8),
  lamp(530, at(80) + 40, 0.8),
  lamp(768, at(16) - 22, 0.9),
  pool(768, at(16)),
  ...torch(744, at(16)),
  ...basket(860, at(16)),
  ...torch(1136, at(16)),
  dawn(990, at(16)),
]);

export const BURN_GLOW = glow([
  ...basket(30, at(0)),
  ...[500, 600, 680].flatMap((x) => [
    { name: 'halo-fire', x, y: at(0) - 46, alpha: 0.85 },
    { name: 'pool-fire', x, y: at(0) - 5, alpha: 0.7 },
  ]),
  ...[404, 454, 504].map((x) => ({
    name: 'window-fire',
    x,
    y: at(0) - 34,
    alpha: 0.9,
    flicker: 0.2,
  })),
  ...[500, 600, 680].flatMap((x) => [sparks(x, at(0)), embers(x, at(0))]),
  ...basket(900, at(0)),
  ...basket(1000, at(0)),
  lamp(1024, at(16) - 2, 0.9),
  pool(1022, at(16), 0.7),
]);

export const TERRACE_GLOW = glow([
  lamp(96, at(16) - 3),
  lamp(330, at(48) - 3),
  lamp(472, at(48) - 3),
  pool(96, at(16)),
  pool(330, at(48)),
  pool(472, at(48)),
  ...torch(700, at(16)),
  ...torch(760, at(16)),
  dawn(730, at(16), true),
  dawn(462, at(48)),
]);

export const COURT_GLOW = glow([
  { name: 'halo-sun', x: 255, y: 92, alpha: 0.4, flicker: 0.02 },
  ...basket(30, at(16)),
  ...basket(244, at(16)),
  lamp(170, at(16) - 3),
  pool(170, at(16)),
]);

export const COURT_SUNRISE = glow([
  { name: 'sun-fan', x: 156, y: 66, alpha: 0.85, pulse: 420 },
  { name: 'halo-sun', x: 255, y: 92, alpha: 0.75, flicker: 0.02 },
]);
