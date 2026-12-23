import { numbered } from './beng-mealea-frames.js';

const FLAME = numbered('flame-lamp', 8);
const FLAME_FOOT = 2;

const row = (rise) => 184 - rise;

// a flame and its halo on every lamp of a zone (24-beng-mealea-lamps.js), each burning as its lamp does:
// `place` gives a lamp's place among the zone's, or 'gate'
export const lampLights = (flames, place = (index) => index) => [
  {
    kind: 'loops',
    plane: 'road',
    loops: flames.map(([x, rise], index) => ({
      frames: FLAME,
      x,
      foot: row(rise) + FLAME_FOOT,
      period: 5,
      phase: index * 3,
      blend: 'lighter',
      lamp: place(index),
    })),
  },
  {
    kind: 'lightSprites',
    plane: 'front',
    lights: flames.map(([x, rise], index) => ({
      name: 'halo-lamp',
      cold: 'her-halo-small',
      x,
      y: row(rise) - 28,
      alpha: 0.55,
      flicker: 0.12,
      lamp: place(index),
    })),
  },
];
