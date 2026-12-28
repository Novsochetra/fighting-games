import { seq } from './banteay-chhmar-air-make.js';

// [x, y, start] each
export const straws = (where, extra = {}) =>
  where.map(([x, y, start]) => ({
    x,
    y,
    start,
    floor: y + 30,
    every: 440,
    speed: 0.13,
    drift: -1,
    spread: 46,
    sway: 3,
    // straw never lands: it thins out on the wind
    lies: 0,
    frames: seq('bc-straw', 4),
    period: 6,
    ...extra,
  }));

// on the plane in front unless told otherwise, as the flood's sheet would cover them
export const ducks = ([from, to], followers, extra = {}, plane = 'front') => ({
  kind: 'swimmers',
  plane,
  swimmers: [
    {
      frames: seq('dress/mt-duck', 2),
      period: 25,
      from,
      to,
      speed: 0.17,
      rest: 90,
      paces: true,
      sink: 4,
      bob: 1,
      wake: 9,
      followers,
      ...extra,
    },
  ],
});
