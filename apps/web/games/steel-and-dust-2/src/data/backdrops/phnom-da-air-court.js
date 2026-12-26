import { COURT_LAMPS_FX, COURT_LAMPS_LIT, COURT_NICHE_LAMPS } from './phnom-da-air-court-lamps.js';
import { LOOSE_SAIL, LOOSE_SAIL_FX } from './phnom-da-air-court-sail.js';
import { COURT_WATER, COURT_WATER_FX, playing } from './phnom-da-air-court-water.js';
import { FLOCK } from './phnom-da-flock.js';

const daylight = (lights) => ({
  kind: 'lightSprites',
  plane: 'back',
  lights: lights.map(([name, x, y, alpha, pulse]) => ({ name, x, y, alpha, pulse })),
});

const petals = (count, wind) => ({
  kind: 'leaves',
  color: 'petals',
  plane: 'front',
  count,
  drift: 1,
  wind,
  shapes: 'petals',
});

// the last of the rain, with the light in it, blown off to the right in two depths and gone before the
// tower: thin and slow over the far water, long and quick nearer
const SUN_SHOWER = [
  { count: 84, speed: 2.8, length: 6, drift: 0.4, alpha: 0.55 },
  { count: 30, speed: 4.6, length: 12, drift: 1, alpha: 0.7 },
].map((depth) => ({
  kind: 'rainSpan',
  plane: 'back',
  color: 'mote',
  from: -60,
  to: 300,
  feather: 120,
  lean: 1,
  ...depth,
}));

// it rings on the water, and taps on the stone, while it falls
const drops = (count) => ({
  kind: 'rainSplashes',
  plane: 'front',
  color: 'mote',
  from: 0,
  to: 340,
  count,
});

// the flock goes by over the guardians' crowns, never in front of their faces
const FLOCK_ROW = 14;

// the low sun through the break in the storm, over the water and onto the guardians
const RAYS = daylight([
  ['shaft-gold-c', 130, 62, 0.6, 520],
  ['shaft-gold-a', 96, 44, 0.5, 430],
  ['shaft-gold-c', 226, 34, 0.42, 610],
]);

// the sun on the court's own far water, drifting along it, as that layer moves
const GLINTS = {
  kind: 'loops',
  plane: 'back',
  loops: [{ frames: playing('court-glints'), x: 135, y: 133, period: 11, parallax: 0.2 }],
};

export const COURT_AIR = {
  ambient: [
    RAYS,
    GLINTS,
    ...SUN_SHOWER,
    drops(6),
    { ...FLOCK, period: 900, y: FLOCK_ROW },
    ...COURT_WATER,
    ...COURT_NICHE_LAMPS,
    LOOSE_SAIL,
    petals(6, 0.45),
  ],
  // the light grows stronger as he calls the water up
  phaseTwo: [
    daylight([
      ['sun-fan', 156, 60, 0.75, 300],
      ['halo-sun', 20, 28, 0.7, 260],
    ]),
    { kind: 'motes', plane: 'front', count: 26, top: 40, bottom: 150, drift: 1 },
    drops(9),
    petals(9, 1.1),
  ],
  // the sky clears over a guardian who is stone again, and the lamp by the door catches
  afterBoss: [
    ...COURT_LAMPS_LIT,
    daylight([
      ['sun-fan', 156, 56, 0.6, 420],
      ['halo-sun', 20, 24, 0.8, 380],
    ]),
    { ...FLOCK, period: 420, y: FLOCK_ROW },
    petals(10, 0.3),
  ],
  fx: [...COURT_WATER_FX, ...COURT_LAMPS_FX, ...LOOSE_SAIL_FX, 'court-road-dusk'],
};
