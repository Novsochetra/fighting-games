import { FIRST_TREE } from '../gallop-scenery.js';
import { LAKE_LIGHT } from './neak-pean-air-edge-land.js';
import { lakeLayers, shimmer } from './neak-pean-scene-layers.js';

// the camera of the first zone starts at the road's own start, 300 before its left wall
const { standing, front } = lakeLayers('edge', 300);

// the island of the temple is so far off that it never moves; the road's own things hide it and give it
// back. It is the very picture the Gallop begins with, behind the mooring tree on its column there
const ISLAND = { shiftX: -8, ...shimmer(106, 120) };

// the plate once more, column on column: past the middle of the way to the Gallop only that zone's own
// plate is drawn, and this side of the tree would change its lake in the open
const PLATE_AGAIN = {
  name: 'edge-plate',
  parallax: 0.03,
  order: -1,
  anchor: 'zone',
  shiftX: -20.52,
  once: true,
  fadeIn: [1108, 1109],
};

export const EDGE_SCENE = {
  // behind the trunk of the old mooring tree on the way to the Gallop (`gl-first-tree`): the two lakes
  // never lie over each other in the open
  cutAt: FIRST_TREE.fromEdge,
  plate: { name: 'edge-plate', parallax: 0.03 },
  grade: { multiply: ['morning', 0.1], sun: ['paleGold', 0.08, 'left'] },
  layers: [
    { ...standing('isle', 0, ISLAND), name: 'gallop-isle0' },
    PLATE_AGAIN,
    standing('haze', 0.18, { drift: 0.025 }),
    standing('mid', 0.25, { ...shimmer(130, 100), airBehind: LAKE_LIGHT }),
    standing('near', 0.55),
    standing('fields', 0.6),
    standing('grove', 0.8),
  ],
  // what stands before the land's end moves as good as with the road
  fronts: [standing('ditch', 1.02, { uncut: true }), front(1.25)],
  ambient: [],
};
