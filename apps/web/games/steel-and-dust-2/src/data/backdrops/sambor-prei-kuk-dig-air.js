import {
  candleLight,
  candlesLight,
  fireLight,
  lampsBehind,
  lanternLight,
  lanternPostLight,
  torchLight,
} from './sambor-prei-kuk-lamps.js';
import { BATS } from './sambor-prei-kuk-wings.js';

// it stands on the last of its ledge, so no light of it lies on a floor there
const LEDGE_TORCH = torchLight(756, 120).filter(({ name }) => name !== 'pool-torch');

// the lamps the zone's dressing stands about (specs/22-sambor-prei-kuk-dig-dress.js)
const DIG_LAMPS = lampsBehind([
  ...lanternLight(193, 48),
  ...candlesLight(161, 176),
  ...lanternLight(380, 56),
  ...candleLight(440, 155),
  ...candlesLight(500, 183),
  ...torchLight(400, 136),
  ...candlesLight(520, 96, 0.8),
  ...lanternPostLight(604, 136),
  ...fireLight(704, 176),
  ...LEDGE_TORCH,
  ...lanternLight(928, 56),
  ...candlesLight(908, 160),
]);

// the seep pool lies along the shallows from 264 to 392; its surface is row 196
const POOL = { from: 264, to: 392, surface: 196 };

// where the root over it ends, and where it and the broken arch drip
const DRIPS = [{ x: 358, y: 176, fall: 20 }];

// a body that drifts one way and crests that drift the other, so the water is never still
// (`color` only lets the strip be drawn: its picture is laid as it is)
const strip = (sprite, drift, extra = {}) => ({
  kind: 'seaStrip',
  plane: 'front',
  color: 'mote',
  sprite,
  drift,
  ...extra,
});

// what stands over the water is given back in it, still, under the crests that run over it; the
// front band lies over the feet of whoever wades
const WATER = [
  { ...strip('dig-pool-deep', 0.06, { swash: { reach: 1, period: 150 } }), ...POOL },
  {
    kind: 'waterStrip',
    plane: 'front',
    ...POOL,
    depth: 6,
    drops: DRIPS.map(({ x }) => x),
  },
  { ...strip('dig-pool-mirror', 0), ...POOL },
  { ...strip('dig-pool-ripple', -0.15), ...POOL },
  { kind: 'trickle', plane: 'front', drift: 1, color: 'glints', drops: true, emitters: DRIPS },
];

// the day from the hole and the lantern over the water, given back by the water and thrown up
// onto the trestles' legs
const reflection = (name, x, alpha, reach) => ({
  name,
  x,
  y: 197,
  alpha,
  flicker: 0.3,
  sway: { reach, period: 34 },
});

const glint = (name, [x, y], sway) => ({ name, x, y, alpha: 0.75, flicker: 0.35, sway });

// two runs of light on a drain's still water, each drifting at its own pace
const drainGlints = (x, y) => [
  glint('dig-drain-glint-a', [x - 5, y], { reach: 3, period: 210 }),
  glint('dig-drain-glint-b', [x + 6, y + 1], { reach: 2, period: 150 }),
];

const GIVEN_BACK = {
  kind: 'lightSprites',
  plane: 'front',
  ride: false,
  lights: [
    { name: 'dig-pool-shaft', x: 334, y: 196, alpha: 0.75, flicker: 0.25 },
    reflection('dig-pool-day', 330, 0.55, 1),
    { ...reflection('dig-pool-lamp', 373, 0.85, 1), y: 196 },
    { name: 'water-wash', x: 330, y: 150, alpha: 0.28, flicker: 0.4 },
    { name: 'water-wash', x: 366, y: 156, alpha: 0.18, flicker: 0.5 },
    // the water in the old drains under the floor
    { name: 'water-wash', x: 176, y: 182, alpha: 0.3, flicker: 0.4 },
    { name: 'water-wash', x: 760, y: 174, alpha: 0.3, flicker: 0.4 },
    ...drainGlints(176, 210),
    ...drainGlints(760, 200),
  ],
};

// earth still running in from the hole he came through, and sifting from the footings' cracks and
// the store's broken floor
const SPILL = {
  kind: 'trickle',
  plane: 'front',
  drift: 1,
  sifts: true,
  emitters: [
    { x: 101, y: 34, fall: 128 },
    { x: 108, y: 34, fall: 136 },
    { x: 180, y: 60, fall: 124 },
    { x: 262, y: 112, fall: 72 },
    { x: 425, y: 80, fall: 56 },
    { x: 496, y: 152, fall: 48 },
    { x: 641, y: 128, fall: 40 },
  ],
};

// a bat or two across the day from the holes, now and then
const DAY_BATS = { ...BATS, period: 760, y: 26 };

export const DIG_LIVE_AIR = [...WATER, GIVEN_BACK, SPILL, DAY_BATS, DIG_LAMPS];
