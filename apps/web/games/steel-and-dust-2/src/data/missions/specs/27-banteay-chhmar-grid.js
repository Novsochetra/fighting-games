import { lastOf } from '../../../lib/lists.js';

const BLOCK = 16;
const ROAD = 300;

// the road's stone lies on the world's 16 px grid; each zone starts `pad` short of it, so `at` turns
// a block into the zone's own offset and `floors` turns [block, rise] steps into its ground
export function gridOf(pad) {
  const at = (block) => block * BLOCK + pad;

  const floors = ({ from, to }, steps) => {
    const rises = [from, ...steps.map(([, rise]) => rise)];
    const corners = steps.flatMap(([block, rise], i) => [
      [at(block), rises[i]],
      [at(block), rise],
    ]);

    return [[-ROAD, from], ...corners, [to, lastOf(rises)]];
  };

  return { at, floors };
}
