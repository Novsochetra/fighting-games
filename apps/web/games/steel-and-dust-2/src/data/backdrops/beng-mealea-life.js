import { ordered } from './beng-mealea-frames.js';

const playing = (names, period, place = {}) => ({
  file: `dress/${names[0]}`,
  frames: names.map((name) => `dress/${name}`),
  period,
  ...place,
});

const FLIGHT = '012345';
const doveFlight = ordered('dove-fly', FLIGHT);
const egretFlight = ['egret-leap-0', ...ordered('egret-fly', FLIGHT)];

// the zone's animals, each a loop on its own spot: a frame named again is a rest, so none of them
// ever moves like a clock. The dove that gives a hidden raider away is every zone's
// (beng-mealea-pieces.js)
const AT_HOME = {
  squirrel: playing(ordered('squirrel', '010101000200101012200'), 9),
  monitor: playing(ordered('monitor', '0000110000230011002323'), 15),
  snail: playing(ordered('snail', '0123'), 26),
  'bat-hang': playing(ordered('bat-hang', '0011001100220011001134443100'), 16),
  spider: playing(ordered('spider', '0000001234567777777676543210'), 11),
  'fish-ring': playing(ordered('fish-ring', '012345677777777777777777777'), 7),
  'butterfly-gold': playing(ordered('butterfly-gold', '0121301210'), 5),
  'butterfly-orange': playing(ordered('butterfly-orange', '0121012130'), 6),
  'butterfly-pale': playing(ordered('butterfly-pale', '1210130121'), 5),
};

// what a scene's own air plays, on the water and in the sky
export const LIFE_IN_THE_AIR = {
  'fish-ring': AT_HOME['fish-ring'],
  frog: playing(ordered('frog', '0323032303230010'), 9),
  dragonfly: playing(ordered('dragonfly', '0123'), 3),
  'egret-fly': playing(ordered('egret-fly', FLIGHT), 7),
  swifts: playing(ordered('swifts', '01234567'), 7),
};

const startled = (names, period, flight) => playing(names, period, { bolts: flight });

// they sit till a hero comes near: `rests` frames of sitting, the leap, then the last `wings` over
// and over as they go; a frog and a lizard go along the ground
const STARTLED = {
  'dove-off': startled([...ordered('dove', '000123'), ...doveFlight], 5, {
    rests: 4,
    restPeriod: 26,
    wings: 6,
    near: 72,
    speed: 2,
    rise: 1.2,
    ticks: 190,
  }),
  'egret-off': startled([...ordered('egret', '0001'), ...egretFlight], 8, {
    rests: 4,
    restPeriod: 34,
    wings: 6,
    near: 110,
    speed: 1.6,
    rise: 0.75,
    ticks: 260,
  }),
  'monitor-off': startled([...ordered('monitor', '0023'), ...ordered('monitor-crawl', '0123')], 7, {
    rests: 4,
    restPeriod: 22,
    wings: 4,
    near: 58,
    speed: 0.8,
    rise: 0,
    ticks: 200,
  }),
  'frog-off': startled([...ordered('frog', '0323'), ...ordered('frog-leap', '012')], 6, {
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
