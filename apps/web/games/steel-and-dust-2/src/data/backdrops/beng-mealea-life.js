import { ordered } from './beng-mealea-frames.js';

const playing = (names, period, place = {}) => ({
  file: `dress/${names[0]}`,
  frames: names.map((name) => `dress/${name}`),
  period,
  ...place,
});

// a dove's tail hangs over the edge it sits on
const DOVE = { sink: 5 };
const DOVE_WINGS = '3454';

// each a loop on its own spot: a frame named again is a rest, so none of them ever moves like a clock.
// The dove that gives a hidden raider away is every zone's
const AT_HOME = {
  squirrel: playing(ordered('squirrel', '010101000200101012200'), 9),
  'fish-ring': playing(ordered('fish-ring', '012345677777777777777777777'), 7),
  'dove-tell': playing(ordered('dove', '012'), 8, DOVE),
  'dove-flight': playing(ordered('dove', DOVE_WINGS + DOVE_WINGS), 5, DOVE),
};

// what a scene's own air plays, on the water and in the sky
export const LIFE_IN_THE_AIR = {
  'fish-ring': AT_HOME['fish-ring'],
  frog: playing(ordered('frog', '0001000010000010'), 9),
  dragonfly: playing(ordered('dragonfly', '01'), 3),
  'egret-fly': playing(ordered('egret', '45676'), 7),
  doves: playing(ordered('dove', DOVE_WINGS), 6),
};

const startled = (names, period, { sink = 0, ...flight }) =>
  playing(names, period, { sink, bolts: flight });

// they sit till a hero comes near: `rests` frames of sitting, the leap, then the last `wings` over
// and over as they go; a frog goes along the ground
const STARTLED = {
  'dove-off': startled(ordered('dove', `00021${DOVE_WINGS}`), 5, {
    ...DOVE,
    rests: 4,
    restPeriod: 26,
    wings: 4,
    near: 72,
    speed: 2,
    rise: 1.2,
    ticks: 190,
  }),
  'egret-off': startled(ordered('egret', '0012345676'), 8, {
    rests: 4,
    restPeriod: 34,
    wings: 5,
    near: 110,
    speed: 1.6,
    rise: 0.75,
    ticks: 260,
  }),
  'frog-off': startled(ordered('frog', '0010123'), 6, {
    rests: 4,
    restPeriod: 16,
    wings: 2,
    near: 48,
    speed: 1.7,
    rise: 0.35,
    ticks: 34,
  }),
};

export const BENG_MEALEA_LIFE = { ...AT_HOME, ...STARTLED };
