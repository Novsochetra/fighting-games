import { lying } from './preah-khan-baray-layer.js';

// The lake from its old landing to the wall, cut from its paintings (`pk_baray_painted.py`); offsets are the camera's into the
// zone. One sun goes with the sky all the way: behind the isle's temple, out over the plain, and down behind the face tower
const SUN_HIDDEN = [636, 664];
// its path lies on the water alone, which comes under it from here on
const PATH_BEGINS = [416, 446];
const NEAR_PATH_BEGINS = [472, 500];
const SUN_DOWN = [1256, 1330];

export const AFTERNOON = { name: 'baray/afternoon', parallax: 0.03, shiftX: -124 };
export const LATER_SKIES = [
  { ...AFTERNOON, name: 'baray/afternoon-late', turn: [700, 1080] },
  { ...AFTERNOON, name: 'baray/afternoon-sunless', turn: SUN_DOWN },
];

const LAPS = { amount: 1, period: 110 };
// each stroke of light is painted once and stands a pixel or two aside from frame to frame
const strokes = (name, y, period) => ({ name: `baray/${name}`, x: 0, y, frames: 4, period });
const farWater = (name, shiftX) =>
  lying(name, 0.75, shiftX, { order: 0.74, ripple: { top: 148, ...LAPS } });

// the bed on both sides of the isle, the boat the lake has left on it, and the water round the isle and before the wall
export const LAKE_BED_LAYERS = [
  farWater('far-water', 300),
  farWater('far-water-east', 1042),
  lying('mud-west', 0.75, -4),
  lying('mud-east', 0.75, 1042),
  lying('isle-painted', 0.75, 300),
  lying('old-boat', 0.75, 280),
  // far off, so the bull never wades through it
  lying('buffalo-far', 0.75, 760, {
    order: 0.755,
    flow: { name: 'baray/buffalo-far-frames', x: 0, y: 0, frames: 8, period: 23 },
  }),
  lying('sun-path', 0.03, 250, {
    ...{ fadeIn: PATH_BEGINS, fadeOut: SUN_HIDDEN, order: 0.76, offsetY: 160 },
    flow: strokes('sun-path-frames', 0, 12),
  }),
];

// over the legs of whoever wades: the near water at the road's own speed, the temple and the sun again on it, and before
// them the feet of the banks
export const NEAR_WATER = [
  // the first landing's piers stand in the mud, not on it
  lying('landing-mud', 1, -24, { order: 1.03, offsetY: 160 }),
  lying('pool-painted', 1, 701, {
    pools: [[701, 911, 174, 'dryLake']],
    flow: strokes('pool-strokes', 174, 17),
  }),
  // what the isle gives back goes with the bull's last steps in it
  lying('isle-glass', 0.75, 625, {
    ...{ fadeOut: [676, 706], order: 1.01 },
    ripple: { top: 174, ...LAPS },
  }),
  lying('sun-path-near', 0.03, 250, {
    ...{ fadeIn: NEAR_PATH_BEGINS, fadeOut: SUN_HIDDEN, order: 1.02, offsetY: 174 },
    flow: strokes('sun-path-near-frames', 0, 12),
  }),
  lying('tongue-feet', 1, 699, { order: 1.03, offsetY: 160 }),
  // the bank itself again over their far ends; it goes before the bull's own feet are on it
  lying('tongue-east', 1, 909, { order: 1.03, offsetY: 160, fadeOut: [706, 720] }),
  lying('last-pool', 1, 1351, {
    pools: [[1351, 1449, 176, 'dryLake']],
    flow: strokes('last-strokes', 176, 17),
  }),
  lying('last-feet', 1, 1349, { order: 1.03, offsetY: 160 }),
  // two stones of the landing stand out into it
  lying('landing-foot', 1, 1436, { order: 1.03, offsetY: 172 }),
];
