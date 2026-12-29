import { lastOf } from '../../../lib/lists.js';

const BLOCK = 16;
const ROAD = 300;

// a zone's left wall is seldom on the world's own columns of blocks: `pad` puts its blocks back on
// them, or a step is drawn up to 8 px from where the hero meets it
export const gridOf = (pad) => {
  const at = (block) => block * BLOCK + pad;

  // a ground written as floors, [block, rise], each level up to the next one's sheer step; `from`
  // is the rise the road before the zone comes in at
  const floors = ({ from, to }, steps) => {
    const rises = [from, ...steps.map(([, rise]) => rise)];
    const corners = steps.flatMap(([block, rise], i) => [
      [at(block), rises[i]],
      [at(block), rise],
    ]);

    return [[-ROAD, from], ...corners, [to, lastOf(rises)]];
  };

  // hollows, blocks and the like written in blocks, [from, to, ...rises]
  const spans = (rows) => rows.map(([from, to, ...rest]) => [at(from), at(to), ...rest]);

  return { at, floors, spans };
};
