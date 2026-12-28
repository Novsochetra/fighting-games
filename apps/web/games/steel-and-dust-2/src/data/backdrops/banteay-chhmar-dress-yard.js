import { playing, still } from './banteay-chhmar-dress-make.js';

// a lantern nobody has come by yet hangs dark; its frames are the same lantern lit
const lantern = (name, lit, options) =>
  playing(name, 4, 7, { file: `dress/${name}`, wakes: 'passed', lit: [lit], ...options });

// how long the dog sleeps before it lifts an ear, and what it does then
const DOG = [0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 2, 3, 3, 3, 2, 1, 0, 0];
const HEN = [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 1];
// he breathes, and now and then his foot moves
const SLEEPER = [0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 2, 0, 2, 0, 0, 1, 1];
const kept = (name, poses, period) => {
  const frames = poses.map((pose) => `dress/${name}-${pose}`);

  return { [name]: { file: frames[0], frames, period } };
};

// the Numbering Yard's own (`yd-`); concepts/stages/banteay-chhmar/scripts/bc_zone_yard.py draws them
export const YARD_PIECES = {
  ...still(`
    yd-hide-stack yd-hide-sand yd-spill-b yd-skin-a yd-skin-b yd-duckboard yd-block-b
    yd-mallet yd-coil yd-wedges yd-chips yd-water-jar yd-saw-horse yd-rollers yd-hat yd-hook`),
  ...still('yd-coals', { lit: [[13, 5]], glow: 'fire' }),
  ...still('yd-gantry yd-crane yd-heap-tall yd-heap-leaf', { behind: true }),
  ...lantern('yd-lamp-post', [29, 23], { pool: 'middle' }),
  ...lantern('yd-lamp-post-b', [6, 23], { pool: 'middle' }),
  ...lantern('yd-lantern-short', [7, 22], { pool: 'middle' }),
  ...lantern('yd-lantern-set', [6, 10]),
  ...playing('yd-wheel', 8, 6),
  ...playing('yd-fall', 6, 4),
  ...kept('yd-dog', DOG, 22),
  ...kept('yd-hen', HEN, 34),
  ...kept('yd-sleeper', SLEEPER, 26),
  // the stone of the gantry, turned by sim/hazards/swing-blocks.js
  ...playing('yd-swing', 21, 6),
};
