// what the Deep is painted with, all of one hand (concepts/stages/phnom-banan/scripts/pb_zone_deep_*.py)
import { holding, playing, still } from './phnom-banan-dress-make.js';

// a crystal rests, then a line of light runs over its faces
const RESTS = 9;
const GLINT = [1, 2, 3, 4, 5];

const glinting = (names) =>
  Object.fromEntries(
    names.map((name) => {
      const files = [...Array(RESTS).fill(0), ...GLINT].map(
        (frame) => `dress/dp-crystal-${name}-${frame}`,
      );

      return [`dp-crystal-${name}`, { file: files[0], frames: files, period: 6, sink: 2 }];
    }),
  );

// a crowd sleeps on, and now and then a few of it stretch
const asleep = (crowd, period) =>
  holding(`dp-sleepers-${crowd}`, [0, 0, 1, 0, 0, 0, 2, 0, 3, 0], { period });

export const PHNOM_BANAN_DEEP_ROCK = {
  // the roof's stone teeth, each slice as tall as the view, laid from its left edge
  ...still('dp-teeth-0 dp-teeth-1 dp-teeth-2 dp-boardwalk', { anchor: 'left' }),
  ...still('dp-bay', { anchor: 'left', behind: true }),
  ...still('dp-spire-a-wet dp-spire-c-wet dp-spire-g', { sink: 3 }),
  ...glinting(['aqua-great', 'aqua-fan', 'aqua-small', 'honey-tall']),
  ...glinting(['aqua-hang', 'honey-hang']),
  ...asleep('row', 26),
  ...asleep('dozen', 31),
  ...asleep('great', 23),
  ...still('dp-rocks-long dp-rocks-round dp-rocks-slab'),
  ...still('dp-mine-cart dp-mine-beam dp-mine-prop', { sink: 1 }),
  // its rail lies a hand over the floor, its sleepers in it
  ...still('dp-mine-rail', { sink: 11 }),
  ...still('hide-deep-sacks hide-deep-tub-sledge', { sink: 1 }),
  // the tub over the island's fighting floor: it sways, and lets a little fall
  ...playing('dp-tub-sway', 8, 11),
  ...still('dp-tub-torn dp-tub-fall'),
};
