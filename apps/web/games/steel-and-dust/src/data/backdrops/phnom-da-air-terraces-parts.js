const playing = (count, name) => Array.from({ length: count }, (_, frame) => `${name}-${frame}`);
const four = (name) => playing(4, name);

// half of each halo's height: its flame lies in its middle
const HALO = { lamp: 23, candle: 13 };

const halo = (kind, x, y, alpha) => ({
  name: `halo-${kind}`,
  x,
  y: y - HALO[kind],
  alpha,
  flicker: 0.2,
});

export const HALOS = {
  kind: 'lightSprites',
  plane: 'road',
  lights: [
    halo('lamp', 306, 169, 0.7),
    halo('lamp', 462, 174, 0.5),
    halo('candle', 626, 124, 0.6),
    halo('candle', 686, 124, 0.6),
    { name: 'terraces/hearth-glow', x: 897, y: 94, alpha: 0.95, flicker: 0.25 },
  ],
};

// the lantern built into the hoist's post, lit: its flame behind the round glass, in front of the post
export const HOIST_LAMP = [
  {
    kind: 'loops',
    plane: 'front',
    loops: [{ frames: four('terraces/hoist-glass'), x: 125, y: 111, period: 6 }],
  },
  {
    kind: 'lightSprites',
    plane: 'front',
    lights: [
      halo('lamp', 125, 114, 0.6),
      { name: 'pool-lamp', x: 96, y: 146, alpha: 0.45, flicker: 0.2 },
    ],
  },
];

// off the raiders' pot, over its crossbar and away with the wind
export const SMOKE = { frames: playing(8, 'terraces/smoke'), x: 909, y: 36, period: 9 };

// what grows out of the walls: rootlets under the vault the frangipani has cracked and under the
// corbel vault, and a young fig and its vine in the last wall, over the rain's stain
export const ROOTED = [
  { frames: four('terraces/root-curtain'), x: 384, y: 143, period: 26 },
  { frames: four('terraces/hung-roots'), x: 792, y: 137, period: 29 },
  { frames: ['terraces/wall-stain'], x: 1142, y: 6 },
  { frames: four('terraces/wall-fig'), x: 1138, y: 0, period: 28 },
];

export const TERRACES_PARTS_FX = [
  ...playing(8, 'terraces/smoke'),
  ...['hoist-glass', 'root-curtain', 'hung-roots', 'wall-fig'].flatMap((name) =>
    four(`terraces/${name}`),
  ),
  'terraces/wall-stain',
  'terraces/hearth-glow',
];
