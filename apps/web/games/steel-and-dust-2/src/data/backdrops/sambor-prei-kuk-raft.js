import { front, overhead, plate } from './sambor-prei-kuk-layers.js';
import { RAFT_AIR } from './sambor-prei-kuk-raft-air.js';
import { DAWN_FRONTS, dawnLayers } from './sambor-prei-kuk-raft-dawn.js';
import { wideFar, wideMid, wideWater } from './sambor-prei-kuk-wide-layers.js';

// the lamp in the outer embankment's niche, burning in the layer itself
const NICHE_LAMP = { name: 'raft-lamp', x: 246, y: 113, frames: 4, period: 8 };

// that embankment, a heap of fallen blocks and the older crossing's arches, between the far bank and the
// rafts; painted from 270 px left of the zone, as the forest hands over
const RUINS = {
  name: 'raft-ruins',
  parallax: 0.7,
  anchor: 'zone',
  once: true,
  fade: true,
  ride: false,
  shiftX: -270,
  flow: NICHE_LAMP,
};

const LAPPING = { name: 'raft-isles-foam', x: 0, y: 181, frames: 4, period: 19 };

// islets silted up over fallen blocks, each with a great tree whose crown fills the sky over the ride,
// between the causeway's ruins and the rafts; the water laps at their feet
const ISLES = {
  name: 'raft-isles',
  parallax: 0.85,
  anchor: 'zone',
  once: true,
  fade: true,
  ride: false,
  flow: LAPPING,
};

// the last islet's tree lets its long pods swing in the wind, each pair in its own time
const SWINGING = { name: 'raft-pods', x: 0, y: 0, frames: 8, period: 15 };
const PODS = {
  ...ISLES,
  name: 'raft-pods-held',
  shiftX: 583,
  offsetY: 50,
  order: 0.851,
  flow: SWINGING,
};

// the near bank's trunk, whose boughs hang over the first screen, and the far bank's, which the scene
// ends behind (`cutAt`), so the moat hands over to the causeway behind it and not by a cross-fade
const HANDOVER = 1190;
const NEAR_TRUNK = {
  name: 'raft-trunk',
  parallax: 1.2,
  anchor: 'zone',
  once: true,
  order: 1.24,
  shiftX: -73,
};
// on the line the forest's scene ends on (its `cutAt`), the road's middle 150 before this zone
const ENTRY_TRUNK = {
  name: 'raft-trunk-entry',
  parallax: 1,
  anchor: 'zone',
  once: true,
  uncut: true,
  // over the light of the morning, which lies on this side of it alone
  order: 1.25,
  shiftX: -150 - 200,
};
const FAR_TRUNK = {
  name: 'raft-trunk-far',
  parallax: 1,
  anchor: 'zone',
  once: true,
  uncut: true,
  // its picture starts with what stands in front of the far landing's foot, the trunk 300 along it
  shiftX: HANDOVER - 300,
};

// light that moves is painted into the layer it lies on, so what stands nearer passes in front of it:
// the candle inside the eight-sided tower's doorway, and the sun on the open water
const DOOR_CANDLE = { name: 'raft-door', x: 545, y: 114, frames: 6, period: 9 };
const SUN_ON_WATER = { name: 'raft-glints', x: 300, y: 0, frames: 4, period: 16 };

export const RAFT_SCENE = {
  plate: plate('back-moat'),
  grade: { multiply: ['clear', 0.04], sun: ['sunGold', 0.08, 'left', 'round'] },
  layers: [
    wideFar('raft-far'),
    wideMid('raft-mid', { flow: DOOR_CANDLE }),
    wideWater('raft-water', {
      ride: false,
      offsetY: 166,
      ripple: { top: 4, amount: 1, period: 110 },
      flow: SUN_ON_WATER,
    }),
    RUINS,
    ISLES,
    PODS,
    ...dawnLayers(SUN_ON_WATER),
  ],
  fronts: [
    ...DAWN_FRONTS,
    overhead('raft-boughs', {
      once: true,
      shiftX: -460,
      hang: { from: 30, to: 120, amount: 2, period: 320 },
    }),
    front('raft-shore', { once: true, shiftX: 100, offsetY: 150 }),
    NEAR_TRUNK,
    ENTRY_TRUNK,
    FAR_TRUNK,
  ],
  ambient: RAFT_AIR,
  // the raiders a shade deeper than the pale water and wood behind them, so they read on the rafts
  raiderTint: ['digShade', 0.18],
  cutAt: HANDOVER,
};
