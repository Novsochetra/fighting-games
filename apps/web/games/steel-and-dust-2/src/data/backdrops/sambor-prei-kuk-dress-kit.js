// a piece of the dressing that moves: its pictures in the order they play, `period` ticks each
export const animated = (names, period, place = {}) => ({
  file: `dress/${names[0]}`,
  frames: names.map((name) => `dress/${name}`),
  period,
  ...place,
});

export const frames = (name, count) => Array.from({ length: count }, (_, i) => `${name}-${i}`);

// long rests between short moves, by the frames named again
export const beats = (name, order) => order.split('').map((frame) => `${name}-${frame}`);

// one row of its foot and two of its shadow lie over the ground's lip
export const ON_SHADOW = { sink: 3 };
