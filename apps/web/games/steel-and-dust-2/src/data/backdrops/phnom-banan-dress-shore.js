// the Riverbank's own pieces, cut by concepts/stages/phnom-banan/scripts/pb_zone_river_dress.py
import { playing, still } from './phnom-banan-dress-make.js';

export const PHNOM_BANAN_SHORE_DRESS = {
  ...still('rb-dugout rb-raider-boat', { sink: 3 }),
  ...still('rb-tuft', { sink: 2 }),
  // set by hand on a bank's face, over the wall and under the water's own light
  ...still('rb-rocks-a rb-rocks-b rb-chute'),
  // heaps where a wall goes down into the water, high on the wall's side; `-r` for a wall on the right.
  // Cut by concepts/stages/phnom-banan/scripts/pb_wall_feet.py
  ...still('wf-earth wf-earth-roots wf-laterite wf-laterite-fern wf-laterite-r wf-lime-low-r'),
  ...playing('rb-trough', 4, 7, { behind: true, sink: 1 }),
  // far off in the river
  ...playing('rb-cooking', 4, 6, { behind: true, sink: 1, lit: [[22, 40]] }),
  // what lies under the river's clear water
  ...still('rb-stones-a rb-stones-b rb-stones-c rb-sunk-pot'),
  ...playing('rb-weed', 6, 13),
};
