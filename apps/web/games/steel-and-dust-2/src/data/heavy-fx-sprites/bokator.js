// the Bokator's own effect strips, in assets/sprites/fx/, laid out as FX_SPRITES's; each name starts
// with `bokator`: the sweep of gold behind a blow, big for a heavy one and small for a quick one,
// anchored on the middle of its curve, and
// the burst of gold where a blow lands, thrown on ahead of it
export const BOKATOR_HEAVY_FX_SPRITES = {
  bokatorSweep: { frameWidth: 98, frameHeight: 77, frames: 6, ticks: 2, anchorX: 90, anchorY: 38 },
  bokatorSweepSmall: {
    frameWidth: 63,
    frameHeight: 50,
    frames: 6,
    ticks: 2,
    anchorX: 57,
    anchorY: 25,
  },
  bokatorBurst: { frameWidth: 61, frameHeight: 63, frames: 6, ticks: 3, anchorX: 1, anchorY: 31 },
};
