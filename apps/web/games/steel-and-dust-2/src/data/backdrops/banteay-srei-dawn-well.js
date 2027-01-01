// the raiders' rope lift up the old well, out of the drowned hall; its pictures are set together by
// concepts/stages/banteay-srei-28/scripts/platform_well.py

// what of its picture stands left of the lift's middle, how tall it is, and how many of its rows lie over the
// platform's own ground
const LEFT = 296;
const ROWS = 246;
const GROUND_ROWS = 40;
// where the middle of the lift stands on the platform's first screen
const LANDS = 76;

export const SD_WELL = {
  carrier: {
    name: 'ride/plat-lift',
    top: 56,
    ropes: [45],
    rope: 'ride/court-rope',
    knot: 2,
    ropeTop: 96,
    dust: true,
    sway: { amount: 1, period: 150 },
  },
  cue: 'light',
  lotus: false,
  daylight: false,
  panned: true,
  carryLayers: true,
  carryFronts: 'clear',
  ambient: [{ kind: 'motes', plane: 'front', count: 20, drift: 0.3, top: 10, bottom: 210 }],
  shaft: {
    height: ROWS - GROUND_ROWS,
    // one picture from the hall's ceiling to the platform's walk line: no course of stone is laid over its ends
    seams: false,
    layers: [
      { name: 'ride/plat-way', x: LANDS - LEFT, from: 0, drifts: 1, join: true },
      { name: 'ride/plat-day', x: LANDS - 44, from: 30, drifts: 1, join: true },
    ],
  },
};
