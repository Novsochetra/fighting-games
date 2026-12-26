import { inOrder, still } from './neak-pean-dress-make.js';

// what stands behind the fighters on the road's own plane, cut from the painting of the drain's wall
export const NEAK_PEAN_CONDUIT_DRESS = {
  // every floor, the vault and the old drain's mouths: one picture laid over the kit's own tiles
  'cz-stone': { anchor: 'left', sink: 80 },
  'cz-pillar': { behind: true },
  // its roots run on down the bricks and before the arches under the basin
  'cz-rootwall': { sink: 69 },
  ...still('cz-heap cz-timbers', { sink: 2, behind: true }),
  'cz-cover': { sink: 2 },
  ...still('cz-block-a cz-block-b', { sink: 2 }),
  'cz-lamp': inOrder('cz-lamp', [0, 1, 0, 2], 8),
  // its throat goes in and out, and then it sits still for long
  'cz-frog': inOrder('cz-frog', [0, 1, 0, 1, ...Array(11).fill(0)], 16),
  ...still('cz-bell cz-roots-40 cz-roots-64 cz-turtle'),
};
