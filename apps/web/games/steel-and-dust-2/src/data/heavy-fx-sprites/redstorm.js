// Red Storm's own effect strips, in assets/sprites/fx/, laid out as FX_SPRITES's; each name starts
// with `redstorm`: the burst where a blow lands and the bigger one of his ultimate, the cuts his
// crossings leave (whole, then half gone) at three tilts, the great crescent that ends it, and the
// hook as the weapon box shows it
export const REDSTORM_HEAVY_FX_SPRITES = {
  redstormBlow: { frameWidth: 26, frameHeight: 22, frames: 3, ticks: 3, anchorX: 13, anchorY: 11 },
  redstormBlast: { frameWidth: 50, frameHeight: 41, frames: 4, ticks: 3, anchorX: 25, anchorY: 20 },
  redstormCutLow: {
    frameWidth: 443,
    frameHeight: 97,
    frames: 2,
    ticks: 5,
    anchorX: 221,
    anchorY: 48,
  },
  redstormCutMid: {
    frameWidth: 433,
    frameHeight: 164,
    frames: 2,
    ticks: 5,
    anchorX: 216,
    anchorY: 82,
  },
  redstormCutSteep: {
    frameWidth: 407,
    frameHeight: 239,
    frames: 2,
    ticks: 5,
    anchorX: 203,
    anchorY: 119,
  },
  redstormCrescent: {
    frameWidth: 699,
    frameHeight: 399,
    frames: 2,
    ticks: 5,
    anchorX: 349,
    anchorY: 199,
  },
  redstormHook: { frameWidth: 30, frameHeight: 30, frames: 1, ticks: 1, anchorX: 15, anchorY: 15 },
};
