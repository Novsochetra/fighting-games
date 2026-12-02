import { PHNOM_KULEN_SCENES } from './phnom-kulen-scenes.js';

// the holy mountain north of the lake at golden dawn: jungle hills, the far falls and a pagoda on
// its hill behind, then each zone's own scene, from the jungle trail and the carved river up past
// the great falls to the brick ruins and the tiger's pool on top
export const PHNOM_KULEN = {
  folder: 'phnom-kulen',
  groundTop: 4,
  cliff: true,
  deep: { from: 32 },
  // the back plate has jungle, not water, under the trail's gully, so the road fills it with earth
  moat: 'gully',
  // the carved river's wet sandstone, the summit's paving over its brick and the pool's rock shelf
  zoneGrounds: {
    river: { name: 'ground-river', top: 0, cliff: 'cliff-river' },
    summit: { name: 'ground-summit', top: 0, cliff: 'cliff-summit' },
    pool: { name: 'ground-pool', top: 0 },
  },
  layers: [{ name: 'back', parallax: 0.03 }],
  scenes: PHNOM_KULEN_SCENES,
  ambient: [
    {
      kind: 'shafts',
      plane: 'back',
      shafts: [
        { x: 120, width: 10 },
        { x: 146, width: 6 },
        { x: 300, width: 12 },
      ],
      slope: -0.3,
      drift: 0.03,
    },
    { kind: 'birds', plane: 'back', period: 1300, y: 40 },
    { kind: 'mist', plane: 'back', y: 164, height: 20, drift: 0.2 },
    { kind: 'motes', plane: 'back', count: 12, drift: 0.3, top: 50, bottom: 170 },
    { kind: 'butterflies', plane: 'back', count: 4, top: 120, bottom: 176, drift: 0.45 },
    { kind: 'leaves', plane: 'front', count: 5, drift: 1.1, wind: 0.15 },
  ],
};
