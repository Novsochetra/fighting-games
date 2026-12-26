import { GATE_TREE } from '../gallop-scenery.js';
import { lakeLayers, shimmer } from './neak-pean-scene-layers.js';

// it shows from half way along the road before the zone, the camera 534 short of its left wall
const { standing } = lakeLayers('gallop', 534);

// the island at one of its sizes, shown as far as the raft has brought it (sim/gallop/isle.js)
const island = (stage) =>
  standing(`isle${stage}`, 0.04, {
    ...shimmer(106, 120),
    shown: (game) => (game.gallop?.isle ?? 0) === stage,
  });

// the Edge's sky and lake go on past the mooring tree and over the walk to the raft, each column where
// the Edge has it; they give way to this scene's own as the raft leaves, before its first fight
const MORNING = {
  name: 'edge-plate',
  parallax: 0.03,
  anchor: 'zone',
  shiftX: -64.08,
  once: true,
  fade: 'ends',
  fadeOut: [-10, 196],
};

export const GALLOP_SCENE = {
  // it ends behind the trunk of the tree on the far bank's gate, on whose other side the Causeway
  // begins (GALLOP_DRESS); over the crown the two skies melt into each other, no wider than the trunk
  // and its boughs cover
  cutAt: GATE_TREE,
  cutBlend: 64,
  // set left, so its own drift leaves no bare column as the camera walks in
  plate: { name: 'gallop-plate', parallax: 0.03, shiftX: -16 },
  grade: { multiply: ['silver', 0.06], sun: ['goldRim', 0.08, 'left'] },
  layers: [
    MORNING,
    // the island hardly moves: it starts near the Edge's size and ends as the Causeway's first
    island(0),
    island(1),
    island(2),
    standing('far', 0.07, shimmer(111, 120)),
    // the columns of each that go by again and again while the raft holds its place at a gallop
    standing('trees', 0.2, { ...shimmer(127, 96), loop: [100, 770] }),
    // the hut and the gate are passed once: what goes by again are its last bare trees
    standing('mid', 0.45, { ...shimmer(153, 80), loop: [1200, 1917] }),
    standing('near', 0.8, { loop: [590, 2000] }),
  ],
  // what goes by before the raft is set by the way it has gone (data/gallop-fronts.js)
  fronts: [],
  ambient: [],
};
