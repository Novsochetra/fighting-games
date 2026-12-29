import { still } from './phnom-banan-dress-make.js';
import { PB_FALL_FX } from './phnom-banan-fall.js';
import { PB_RIDE_FX } from './phnom-banan-hoist.js';

// the pictures any zone's air may play, from `fx/`; the flood loads its own sheets
const playing = (count, ...names) =>
  names.flatMap((name) => Array.from({ length: count }, (_, frame) => `${name}-${frame}`));

export const PHNOM_BANAN_FX = [
  ...PB_FALL_FX,
  ...PB_RIDE_FX,
  ...playing(4, 'glints', 'glints-pale'),
];

// the waters with sheets of their own, named by a zone's `flood: { look }`; any other is the plain one
export const PHNOM_BANAN_FLOOD_LOOKS = ['river', 'bridge', 'shrine', 'deep'];

// what lies and swims under the clear water of each scene, as neak-pean-drowned.js writes it
const BED = 198;

export const PHNOM_BANAN_DROWNED = {
  river: {
    floor: { row: BED, spans: [[-384, 1280]] },
    shoals: [
      { x: [880, 950], y: 205, count: 5, ticks: 620, start: 90 },
      { x: [1040, 1140], y: 204, count: 7, ticks: 700 },
    ],
  },
  // no bed shows here: the river is deep under the bridge
  bridge: {
    shoals: [
      { x: [120, 214], y: 204, count: 6, ticks: 660, start: 40 },
      { x: [530, 612], y: 205, count: 8, ticks: 540, start: 210 },
      { x: [686, 742], y: 204, count: 4, ticks: 480, start: 330 },
    ],
  },
  deep: {
    // rocks that stand on the river's bed, their heads out of the water
    things: [
      [300, 'dp-rocks-round', 219],
      [398, 'dp-rocks-long', 217],
      [508, 'dp-rocks-slab', 220],
      [630, 'dp-rocks-round', 221],
    ],
    shoals: [{ x: [338, 410], y: 204, count: 5, ticks: 760 }],
  },
};

// what comes down in the caves, among the dressing's pieces: the dripstone, and the tub of guano held
// by its rope, the rope cut, and the tub alone
export const PHNOM_BANAN_FALLING_BLOCKS = {
  shatter: 'zs-drop',
  prop: 'dp-tub-sway',
  propFallen: 'dp-tub-torn',
  propStone: 'dp-tub-fall',
};

export const PHNOM_BANAN_FALLING_DRESS = still('dp-tub-held dp-tub-cut dp-tub-down');
