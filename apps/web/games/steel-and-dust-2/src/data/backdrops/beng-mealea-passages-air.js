import { numbered } from './beng-mealea-frames.js';
import { PASSAGES_LIGHT } from './beng-mealea-passages-light.js';
import { PASSAGES_WATER } from './beng-mealea-passages-water.js';

const motes = (colour, x, y, phase) => ({
  ...{ frames: numbered(`motes-${colour}`, 4), x, y, period: 20, phase },
  ...{ blend: 'lighter', alpha: 0.8 },
});

// three that stay when the others have burst out of the vault: over the hall, and in the hoist's shaft
const BAT = numbered('pass-bat', 6);
const FAR_BAT = numbered('pass-bat-far', 6);
const across = (y, [from, to], { frames = BAT, speed, every, start }) => ({
  ...{ frames, period: 4, blend: 'source-over' },
  ...{ y, from, to, speed, every, start },
});
const STRAGGLERS = {
  kind: 'seaTrails',
  plane: 'road',
  trails: [
    across(58, [330, 566], { speed: 1.1, every: 520, start: -120 }),
    across(74, [560, 250], { frames: FAR_BAT, speed: 1.4, every: 710, start: -400 }),
    across(46, [1180, 960], { speed: 1.2, every: 470, start: -90 }),
  ],
};

export const PASSAGES_AIR = [
  ...PASSAGES_LIGHT,
  ...PASSAGES_WATER,
  // dust in the evening that falls in, and in the light of the lamps
  {
    kind: 'loops',
    plane: 'front',
    loops: [
      motes('pale', 30, 46, 0),
      motes('gold', 200, 96, 31),
      motes('pale', 448, 34, 57),
      motes('pale', 488, 112, 19),
      motes('gold', 760, 96, 40),
      motes('gold', 900, 92, 12),
      motes('pale', 1050, 50, 70),
    ],
  },
  STRAGGLERS,
  // off the roof the raiders have propped
  {
    kind: 'trickle',
    plane: 'front',
    emitters: [604, 628, 644, 676, 694].map((x) => ({ x, y: 137 })),
  },
];
