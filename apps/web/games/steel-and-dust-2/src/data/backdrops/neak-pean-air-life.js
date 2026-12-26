import { frames } from './neak-pean-air-kit.js';

export { FAR_VISITOR, flock, spaced, visitor } from './neak-pean-air-birds.js';
export { haze, sunRoad } from './neak-pean-air-far.js';
export { shine } from './neak-pean-air-lamps.js';
export { butterfly, dragonfly, litter } from './neak-pean-air-small.js';

// a fish under the clear water, to and fro between two columns: 'carp', 'carp-small' or 'fry'; it
// shows only while the water stands over it, and goes on the `road` plane so it is seen in
export const fish = (name, [from, to], y, { ticks = 300, rest = 60, start = 0 } = {}) => ({
  frames: frames(`air-${name}`, 4),
  period: 9,
  wet: true,
  path: { kind: 'swim', x: [from, to], y, ticks, rest, start },
});

// px from one small fish to the next, half its own length clear, and how far each keeps out of the line
// they swim
const FISH_APART = 23;
const ASIDE = [0, 1, -1, 1, 0, -1, 1];

// a few silver barbs one behind the other on one bent line between two columns, each turning where the
// one before it turned (np-shoal-path.js)
export const shoal = ([from, to], y, { count = 5, ticks = 420, bend = 4, start = 0 } = {}) =>
  Array.from({ length: count }, (_, i) => ({
    frames: [0, 1, 0, 2].map((beat) => `fry-barb-${beat}`),
    poses: { turning: ['fry-barb-3'] },
    period: 7,
    phase: i * 5,
    wet: true,
    path: {
      kind: 'shoal',
      x: [from, to],
      y,
      ticks,
      rest: 22,
      bend,
      start,
      late: Math.round((i * FISH_APART * ticks) / Math.abs(to - from)),
      aside: ASIDE[i % ASIDE.length],
    },
  }));

// swallows skimming across the zone from one spot to the other, a little washed into the sky so
// they are never the hardest thing on it
export const swallow = (from, to, { every = 560, start = 0 } = {}) => ({
  frames: frames('dress/swallows', 4),
  period: 5,
  alpha: 0.75,
  path: { kind: 'cross', from, to, ticks: 260, every, start, bob: 10 },
});

// sparks of the sun on the water, each on its own beat; `gold` in the low sun
export const glitter = (spots, { parallax = 1, gold = false } = {}) =>
  spots.map(([x, y], i) => {
    const name = gold ? 'air-star-gold' : 'air-star';

    return {
      frames: ['air-off', 'air-off', `${name}-0`, `${name}-1`, `${name}-2`, `${name}-3`, 'air-off'],
      period: 8,
      phase: i * 23,
      x,
      y: y - 2,
      parallax,
    };
  });

export const motes = (x, [top, floor], { count = 8, wide = 40 } = {}) =>
  Array.from({ length: count }, (_, i) => ({
    frames: ['air-mote'],
    alpha: 0.4 + (i % 3) * 0.2,
    path: {
      kind: 'wander',
      x: x + ((i * 37) % wide),
      y: top + ((i * 61 + 17) % (floor - top)),
      reach: [9, 7],
      pace: 700 + i * 90,
      start: i * 131,
    },
  }));
