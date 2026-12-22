import {
  CUT_FLOOD_FLASH,
  CUT_LAID,
  CUT_LIGHTS,
  CUT_LIGHTS_FX,
  CUT_STORM,
  CUT_WARMTH,
} from './phnom-da-air-cut-lights.js';
import { CUT_ADRIFT, CUT_ADRIFT_FX, CUT_AFLOAT, CUT_MIRRORS } from './phnom-da-air-cut-adrift.js';
import {
  CUT_COVER_WATER,
  CUT_DRIPS,
  CUT_DRIP_RINGS,
  CUT_REFLECTIONS,
  CUT_WATER,
  CUT_WATER_FX,
  four,
} from './phnom-da-air-cut-water.js';

const LEFT = -300;
const RIGHT = 1152;
// the uncut spur keeps the rain off the cart ramp, the block stack off its own strip of the bench
const SPUR = [632, 728];
const BLOCKS = [80, 144];
// nor does it fall in the gallery, the niche or the smith's hollow: [from, to, top, foot]
const SHELTERS = [
  [74, 182, 134, 182],
  [397, 431, 118, 160],
  [817, 879, 82, 120],
];

const FAR_RAIN = { plane: 'back', count: 90, speed: 3.4, length: 11, drift: 0.5 };
// long and dim behind the play, a depth between the far rain and the near
const LONG_RAIN = { plane: 'back', count: 64, speed: 5.6, length: 27, drift: 0.8, alpha: 0.28 };
const NEAR_RAIN = { plane: 'front', count: 84, speed: 4.8, length: 15, drift: 1.2 };
const rainOver = (from, to) =>
  [FAR_RAIN, LONG_RAIN, NEAR_RAIN].map((rain) => ({
    kind: 'rainSpan',
    from,
    to,
    lean: 1.2,
    shelters: SHELTERS,
    ...rain,
  }));

// over the yard and the camp drawn before the rock that stands before the flood, so it hides their
// rings, and only near the water's line, where the camp's front rises at the last level
const splashes = (from, to, ringDepth) => ({
  kind: 'rainSplashes',
  plane: 'front',
  from,
  to,
  count: Math.round((24 * (to - from)) / 424),
  ...(ringDepth !== undefined && { ringDepth }),
});

const numbered = (name, count) => Array.from({ length: count }, (_, i) => `${name}-${i}`);
const SPARKS = numbered('dress/cut-sparks', 8);
// leaves the gusts tear off the fig, then none for a while
const TORN = [...numbered('dress/cut-torn', 10), ...Array(21).fill('dress/cut-ring-none')];

const FIRE_AND_SPRAY = [
  { frames: SPARKS, x: 848, y: 52, period: 6, blend: 'lighter' },
  { frames: TORN, x: 478, y: 14, period: 4 },
  { frames: four('spray'), x: 320, foot: 180, period: 9, alpha: 0.7 },
  { frames: four('spray'), x: 730, foot: 156, period: 9, phase: 4, alpha: 0.45 },
];

// the village's buffalo and her calf, still on their way to the hill
const BUFFALO = {
  frames: four('dress/cut-buffalo'),
  period: 14,
  from: 430,
  to: 740,
  speed: 0.2,
  rest: 90,
  paces: true,
  sink: 1,
  bob: 1,
  bobPeriod: 140,
  wake: 30,
  followers: [{ frames: four('dress/cut-calf'), behind: 46 }],
};

const ON_THE_FLOOD = [...CUT_MIRRORS, ...CUT_REFLECTIONS, ...CUT_DRIP_RINGS];

// the camp's and the yard's own rock before the flood, and the shaft in it: they come out from under the
// cover as it gives, so no slab of water stands between the yard and the cave
const OPENS = { x: 1080, y: 158, speed: 30 };
const FACES = {
  kind: 'loops',
  plane: 'front',
  loops: [
    ...CUT_COVER_WATER,
    { frames: four('dress/cut-whirl'), x: 1080, y: 1, period: 3, onWater: true, braces: true },
    { frames: ['dress/cut-yard-face'], x: 1026, y: 160, opens: OPENS },
    { frames: ['dress/cut-camp-face'], x: 819, y: 160, opens: OPENS },
    { frames: ['ride/fall-hole'], x: 1080, y: 152, opens: OPENS },
    { frames: ['dress/cut-hole-lips'], x: 1080, y: 154, opens: OPENS },
    { frames: four('froth-20'), x: 910, y: -6, period: 6, onWater: true, shows: [166, 159] },
  ],
};

// the fall passes behind the fallen trunk and wets it
const TRUNK_WET = { frames: ['dress/cut-trunk-wet'], x: 320, y: 121 };

export const CUT_AIR = {
  ambient: [
    CUT_FLOOD_FLASH,
    splashes(SPUR[1], RIGHT, 10),
    { kind: 'loops', plane: 'front', loops: ON_THE_FLOOD },
    { kind: 'loops', plane: 'near', loops: CUT_AFLOAT },
    { kind: 'swimmers', plane: 'near', part: 'body', swimmers: CUT_ADRIFT },
    FACES,
    ...rainOver(LEFT, SPUR[0]),
    ...rainOver(SPUR[1], RIGHT),
    CUT_LAID,
    { kind: 'loops', plane: 'road', loops: CUT_WATER },
    { kind: 'swimmers', plane: 'road', part: 'body', swimmers: [BUFFALO] },
    { kind: 'swimmers', plane: 'front', part: 'wake', swimmers: [BUFFALO] },
    CUT_LIGHTS,
    { kind: 'loops', plane: 'front', loops: [TRUNK_WET, ...FIRE_AND_SPRAY] },
    CUT_WARMTH,
    splashes(LEFT, BLOCKS[0]),
    splashes(BLOCKS[1], SPUR[0]),
    { kind: 'trickle', plane: 'front', drift: 1, drops: true, emitters: CUT_DRIPS },
    ...CUT_STORM,
    { kind: 'steamWisps', plane: 'front', emitters: [{ x: 862, y: 78 }], alpha: 0.5 },
    { kind: 'leaves', plane: 'front', count: 14, drift: 1, wind: 1.6 },
    { kind: 'hideTell', plane: 'front' },
  ],
  fx: [
    'cut-flash',
    'dress/cut-yard-face',
    'dress/cut-camp-face',
    'dress/cut-hole-lips',
    ...four('dress/cut-whirl'),
    'ride/fall-hole',
    'dress/cut-trunk-wet',
    ...CUT_WATER_FX,
    ...CUT_ADRIFT_FX,
    ...CUT_LIGHTS_FX,
    ...four('dress/cut-buffalo'),
    ...four('dress/cut-calf'),
    ...SPARKS,
    ...numbered('dress/cut-torn', 10),
    ...four('stair'),
  ],
};
