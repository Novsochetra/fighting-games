const four = (name) => [0, 1, 2, 3].map((frame) => `${name}-${frame}`);

// the stretches of washed-out dike, as `STRETCHES` in pd_zone_fields_shade.py has them: each one's
// middle, and the row its highest hollow begins on
const STRETCHES = [
  ['dike', 188, 144],
  ['road', 492, 144],
  ['levee', 956, 136],
];

// the clay's shade on what is seen through its hollows, laid behind the dikes
export const UNDER = {
  kind: 'loops',
  plane: 'back',
  loops: STRETCHES.map(([name, x, y]) => ({ frames: [`dress/fields-under-${name}`], x, y })),
};

// and on the flood before them, with each post's picture broken up in it
export const ON_WATER = {
  kind: 'loops',
  plane: 'front',
  loops: STRETCHES.map(([name, x], phase) => ({
    frames: four(`dress/fields-wet-${name}`),
    x,
    y: 1,
    period: 22,
    phase: phase * 9,
    onWater: true,
  })),
};

export const SHADE_PICTURES = [...UNDER.loops, ...ON_WATER.loops].flatMap(({ frames }) => frames);
