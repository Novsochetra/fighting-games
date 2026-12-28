// the Bokator's own effect strips, in assets/sprites/fx/, laid out as FX_SPRITES's; each name starts
// with `bokator`: the sweep of fire behind a kick, big, small and flat, anchored on the middle of its
// curve; the plume a rising knee climbs, from the ground; the comet of a fist, by its tip; and the
// burst where a blow lands, thrown on ahead of it. Each opens in two steps and is whole on the
// third, but a burst, which is whole at once
export const BOKATOR_HEAVY_FX_SPRITES = {
  bokatorSweep: {
    frameWidth: 100,
    frameHeight: 100,
    frames: 8,
    ticks: 2,
    anchorX: 92,
    anchorY: 48,
  },
  bokatorSweepSmall: {
    frameWidth: 64,
    frameHeight: 64,
    frames: 8,
    ticks: 2,
    anchorX: 58,
    anchorY: 31,
  },
  bokatorRing: { frameWidth: 112, frameHeight: 32, frames: 8, ticks: 2, anchorX: 104, anchorY: 16 },
  bokatorRise: {
    frameWidth: 128,
    frameHeight: 128,
    frames: 8,
    ticks: 2,
    anchorX: 58,
    anchorY: 126,
  },
  bokatorFist: { frameWidth: 88, frameHeight: 88, frames: 6, ticks: 2, anchorX: 78, anchorY: 48 },
  bokatorFistSmall: {
    frameWidth: 52,
    frameHeight: 52,
    frames: 6,
    ticks: 2,
    anchorX: 45,
    anchorY: 29,
  },
  bokatorBurst: { frameWidth: 44, frameHeight: 44, frames: 6, ticks: 2, anchorX: 10, anchorY: 22 },
  bokatorHit: { frameWidth: 76, frameHeight: 76, frames: 6, ticks: 2, anchorX: 17, anchorY: 38 },
};
