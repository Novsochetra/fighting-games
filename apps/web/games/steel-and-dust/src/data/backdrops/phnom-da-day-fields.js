// where the straw-pale break in the sky lets the day through (`day_pieces` in pd_zone_fields_day.py
// prints each place): a slanting shaft behind the road, and what it makes of the road's own things
const SHAFTS = [
  ['landing', -99.5, 20],
  ['rick', 274, 16],
  ['boat', 523.5, 16],
  ['bank', 762.5, 18],
];

// some of it always stands and the rest comes and goes with the cloud, a shaft and what it lights at
// one time, as both keep the same places in their lists
const STANDS = 0.62;
const COMES = 0.5;
const CLOUD = 640;

const lightOf = (part) =>
  SHAFTS.flatMap(([name, x, y]) => {
    const picture = { name: `dress/fields-${part}-${name}`, x, y };

    return [
      { ...picture, alpha: STANDS, flicker: 0 },
      { ...picture, alpha: COMES, pulse: CLOUD },
    ];
  });

export const SHAFTS_OF_DAY = { kind: 'lightSprites', plane: 'back', lights: lightOf('ray') };
const LIT_BY_DAY = { kind: 'lightSprites', plane: 'road', lights: lightOf('lit') };

const four = (name) => [0, 1, 2, 3].map((frame) => `${name}-${frame}`);

// the landing's shaft goes on over the flood before its path, and the last one's lies pale on the water
// beside the buffalo and behind her; in the levee's hollow the open sky glints on it
const SUN_ON_WATER = {
  kind: 'loops',
  plane: 'front',
  loops: [
    { x: 6, y: 4, period: 12, phase: 7, alpha: 0.7 },
    { x: 838, y: 1, period: 11 },
    { x: 796, y: -2, period: 13, phase: 5, alpha: 0.6 },
    { x: 934, y: 2, period: 14, phase: 3, alpha: 0.6 },
  ].map((loop) => ({
    ...loop,
    frames: four('dress/fields-sunwater'),
    onWater: true,
    blend: 'lighter',
  })),
};

// what stands on the dikes keeps the light off the turf to its right
const CASTS = {
  kind: 'loops',
  plane: 'road',
  loops: [
    ['dike', 216, 116],
    ['road', 500, 116],
    ['levee', 956, 114],
  ].map(([name, x, y]) => ({ frames: [`dress/fields-cast-${name}`], x, y })),
};

// the side of the washed-out clay the light never finds (`gloom_pieces` in pd_zone_fields_gloom.py
// prints each place)
const GLOOM = {
  kind: 'loops',
  plane: 'road',
  loops: [
    ['dike', 188, 133],
    ['road', 492, 131],
    ['levee', 956, 130],
  ].map(([name, x, y]) => ({ frames: [`dress/fields-gloom-${name}`], x, y })),
};

export const DAY_ON_ROAD = [GLOOM, CASTS, LIT_BY_DAY];
export const DAY_ON_WATER = [SUN_ON_WATER];

export const DAY_PICTURES = [
  ...[...SHAFTS_OF_DAY.lights, ...LIT_BY_DAY.lights].map(({ name }) => name),
  ...[...SUN_ON_WATER.loops, ...GLOOM.loops, ...CASTS.loops].flatMap(({ frames }) => frames),
];
