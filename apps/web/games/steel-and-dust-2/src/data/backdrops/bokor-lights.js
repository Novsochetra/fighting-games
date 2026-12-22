// the 12 lays a beam's floor ellipse on the tiles' top strip, just under the walk line
const onFloor = (name, x, floor, height) => ({ name, x, y: floor - height + 12, height });

const lamp = (x, floor, height = 72) => ({
  ...onFloor('pool-lamp', x, floor, height),
  alpha: 1,
});

export const TERRACE_GLOW = {
  kind: 'lightSprites',
  plane: 'front',
  lights: [
    lamp(484, 184),
    ...[840, 920, 1000].map((x) => lamp(x, 168)),
    lamp(1080, 176),
    { ...onFloor('pool-chandelier', 944, 168, 96), alpha: 1 },
  ],
};

// laid twice so the cone reads against the dark brick
const day = (name, x, floor, height) => {
  const cone = { name, x, y: floor - height + 4, alpha: 0.85, flicker: 0.05 };

  return [cone, { ...cone, alpha: 0.45 }];
};

const CELLAR_CONES = [
  ['shaft-day-160', 40, 160, 168],
  ['shaft-day-124', 304, 188, 132],
  ['shaft-day-96', 824, 152, 104],
];

export const CELLAR_GLOW = {
  kind: 'lightSprites',
  plane: 'front',
  lights: [
    ...CELLAR_CONES.flatMap((cone) => day(...cone)),
    lamp(156, 184, 56),
    lamp(572, 168, 64),
    lamp(1004, 184, 64),
  ],
};

export const CELLAR_CONE_MOTES = {
  kind: 'coneMotes',
  plane: 'front',
  count: 9,
  cones: CELLAR_CONES.map(([, x, floor, height]) => ({
    x,
    top: floor - height + 20,
    bottom: floor,
    width: 56,
  })),
};

// faint, as the skylight well's own picture carries the glow
export const ROOF_GLOW = {
  kind: 'lightSprites',
  plane: 'front',
  lights: [{ name: 'halo-amber', x: 272, y: 186, width: 28, height: 28, alpha: 0.2, flicker: 0.1 }],
};

export const BEACON_LIT = {
  kind: 'lightSprites',
  plane: 'front',
  lights: [
    { name: 'halo-amber', x: 372, y: 26, alpha: 1, flicker: 0.2 },
    { name: 'halo-amber', x: 372, y: 26, alpha: 0.6, flicker: 0.3 },
  ],
};

export const ROOF_LAMPS = {
  kind: 'lampIntro',
  plane: 'front',
  lightFrom: 16,
  step: 44,
  ramp: 14,
  lamps: [
    { x: 372, head: 115, pool: { y: 152, width: 36 } },
    { x: 200, head: 136, pool: { y: 185, width: 60 }, glass: true },
    { x: 24, head: 136, pool: { y: 185, width: 60 }, glass: true },
  ],
};

const pool = (x, floor, width, alpha) => ({
  name: 'pool-amber',
  x,
  y: floor - Math.round((14 * width) / 120),
  width,
  height: Math.round((14 * width) / 60),
  alpha,
  flicker: 0.2,
});

export const ROAD_GLOW = {
  kind: 'lightSprites',
  plane: 'front',
  lights: [
    pool(906, 121, 44, 1),
    pool(500, 201, 32, 0.9),
    { name: 'halo-candle', x: 500, y: 176, alpha: 0.8, flicker: 0.25 },
    { name: 'halo-amber', x: 1069, y: 43, alpha: 0.9, flicker: 0.15, whenReady: true },
  ],
};

export const HEATH_GHOSTS = {
  kind: 'ghostLights',
  plane: 'back',
  lights: [
    { x: 80, y: 96, drift: 0.4 },
    { x: 220, y: 132, drift: 0.4 },
    { x: 360, y: 112, drift: 0.4 },
    { x: 500, y: 146, drift: 0.4 },
    { x: 440, y: 124 },
  ],
};
