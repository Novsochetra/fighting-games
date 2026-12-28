import { playing, still } from './banteay-chhmar-dress-make.js';

// the wall behind the vigil is a layer of the scene
const onWall = (x, y, pool = 'small') => ({ lit: [[x, y]], poolOnWall: true, pool });

// `zg-`: cut by concepts/stages/banteay-chhmar/scripts/bc_zone_gallery.py
export const GALLERY_MORE_PIECES = {
  ...still(`
    zg-heap-little zg-heap-drum zg-winch zg-fern zg-fern-low zg-roots zg-roots-slim
    zg-mallet zg-rope zg-jar zg-bench zg-tea zg-rollers zg-lotus-bowl zg-marigold-pot hide-heap
    hide-crates-dusk`),
  ...still('zg-heap-tall zg-heap-right zg-frame', { behind: true }),
  ...playing('zg-crane', 12, 13, { behind: true }),
  ...playing('zg-spout', 6, 5, { behind: true }),
  ...playing('zg-vigil-wide', 4, 8, onWall(25, 5, 'middle')),
  ...playing('zg-vigil', 4, 8, onWall(15, 4)),
  ...playing('zg-vigil-few', 4, 8, onWall(10, 3)),
  ...playing('zg-oil-lamp', 4, 8, onWall(6, 2)),
  ...playing('zg-coals', 4, 11, { lit: [[14, 7]], pool: 'middle', glow: 'fire' }),
  ...playing('zg-lantern', 4, 9, { lit: [[6, 18]], pool: 'middle' }),
  ...playing('zg-lamp-post', 4, 10, { lit: [[6, 24]], pool: 'middle' }),
};
