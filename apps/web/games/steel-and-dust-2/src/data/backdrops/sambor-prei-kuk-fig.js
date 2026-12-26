import { birdsAcross } from './sambor-prei-kuk-air.js';
import { FIG_DOVES, FIG_LEAVES, pitDay } from './sambor-prei-kuk-fig-pit.js';
import { CAMP_FIRE, FIG_LAMPS, GAP_DAY } from './sambor-prei-kuk-fig-lamps.js';
import { landmark, plate, strip } from './sambor-prei-kuk-layers.js';
import { BUTTERFLIES } from './sambor-prei-kuk-wings.js';

// the leaves let the sun through in patches that move with them, each on its own floor's row
const dapple = (at, row, name = 'fig-dapple-a') => ({
  name,
  x: at,
  y: row - 3,
  alpha: 0.6,
  flicker: 0.25,
  sway: { reach: 3, period: 340 },
});

const DAPPLE = {
  kind: 'lightSprites',
  plane: 'front',
  lights: [
    dapple(60, 120),
    dapple(148, 120, 'fig-dapple-b'),
    dapple(262, 120),
    dapple(340, 120, 'fig-dapple-b'),
    dapple(410, 136),
    dapple(520, 136, 'fig-dapple-b'),
    dapple(706, 136),
    dapple(816, 136, 'fig-dapple-b'),
    dapple(930, 168),
    dapple(1086, 168, 'fig-dapple-b'),
  ],
};

// beams far back in the wood, all from the upper left, each group breathing on its own
const FAR_BEAMS = {
  kind: 'lightSprites',
  plane: 'back',
  stirs: 1.6,
  lights: [
    { name: 'fig-fan', x: 190, y: -24, parallax: 0.3, alpha: 0.3, pulse: 640 },
    { name: 'fig-fan', x: 420, y: -30, parallax: 0.3, alpha: 0.26, pulse: 780 },
    { name: 'fig-fan', x: 600, y: -20, parallax: 0.3, alpha: 0.3, pulse: 700 },
  ],
};

// one narrow beam finds the pit under the root, one the fig tower's candles, one the diggers' camp
const beam = (x, y) => ({ name: 'fig-beam', x, y, width: 56, alpha: 0.24, flicker: 0.1 });

const NEAR_BEAMS = {
  kind: 'lightSprites',
  plane: 'front',
  stirs: 1.8,
  lights: [beam(472, -40), beam(744, -40)],
};

// a candle somebody keeps inside the fig tower's doorway
const CANDLES = {
  kind: 'lightSprites',
  plane: 'back',
  lights: [{ name: 'candle-halo', x: 361, y: 122, parallax: 0.75, alpha: 0.7, flicker: 0.25 }],
};

// the seep's two ends run in behind heaps of fallen brick, from ten rows over its top to the screen's foot
const bank = (sprite, from) => ({
  ...{ kind: 'seaStrip', plane: 'front', color: 'mote', sprite, from, to: from + 46 },
  ...{ surface: 186, drift: 0, alpha: 1 },
});

// the seep's own top line is one straight stroke: this lies on it, under whoever wades
const SEEP_TOP = {
  ...{ kind: 'seaStrip', plane: 'behind', color: 'mote', sprite: 'fi-seep-top' },
  ...{ from: 404, to: 612, surface: 196, drift: 0, alpha: 1 },
};

const FIG_AIR = [
  SEEP_TOP,
  bank('fi-bank-a', 392),
  bank('fi-bank-b', 580),
  { kind: 'motes', plane: 'back', count: 24, drift: 0.4, top: 40, bottom: 180 },
  FAR_BEAMS,
  CANDLES,
  birdsAcross([{ from: -40, to: 640, y: 54, speed: 0.8, every: 1500, start: 240 }], 0.3),
  FIG_DOVES,
  { ...BUTTERFLIES, count: 3, top: 90, bottom: 130, drift: 0.6 },
  ...pitDay({ ...beam(330, 10), alpha: 0.3 }),
  NEAR_BEAMS,
  GAP_DAY,
  CAMP_FIRE,
  FIG_LAMPS,
  FIG_LEAVES,
  DAPPLE,
  { kind: 'motes', plane: 'front', count: 8, drift: 1.1, top: 40, bottom: 180 },
  { kind: 'leaves', plane: 'front', count: 14, drift: 1.1, wind: 0.12, fleck: true },
];

// what hangs nearest the eye here stays above when the floor gives way: none of it in the Dig below
const LEFT_BEHIND = { fadeOut: [1160, 1400] };

export const FIG_SCENE = {
  // the ravine's cut keeps this wood whole, so it ends with its own floor's fall: none of it over the Dig
  cutOwnEnd: true,
  plate: plate('back-fig'),
  grade: { multiply: ['leaf', 0.08], sun: ['sunGold', 0.1, 'left', 'round'] },
  // raiders in brown on brown brick are lifted a little toward the wood's pale haze, and no more, or
  // their red cloth turns to rose; the lift takes their dark outline with it, so the rim gives it back
  enemyTint: ['figMist', 0.22, 'screen', 'figEdge'],
  layers: [
    strip('fig-far', 0.12),
    strip('fig-mid', 0.25),
    strip('fig-near', 0.45, { ride: false }),
    landmark('fig-tower', 0.75, 200),
  ],
  fronts: [
    {
      name: 'fig-hang',
      parallax: 1.12,
      anchor: 'zone',
      shiftX: -40,
      hang: { to: 150, amount: 5, period: 420 },
      ...LEFT_BEHIND,
    },
    { name: 'fig-boughs', parallax: 1.2, anchor: 'zone', shiftX: -60, offsetY: -12, bob: 1 },
    { name: 'fig-front', parallax: 1.3, anchor: 'zone', offsetY: 168, ...LEFT_BEHIND },
  ],
  ambient: FIG_AIR,
};
