import { KRUT_WIND_FX_SPRITES } from './fx-sprites-krut-wind.js';

const PLUMES = {
  ...{ frameWidth: 112, frameHeight: 76, frames: 32, ticks: 2 },
  ...{ anchorX: 56, anchorY: 73 },
};

// what Krut leaves in the air and on the ground (concepts/stages/preah-khan-kampong-svay/scripts/): his feathers
// (pk_pixellab_feather.py, pk_pixellab_plumes.py) at the hero sprites' resolution; his shadows (pk_krut_painted_wind.py) at half of it, a pixel to a world
// pixel, so they are drawn at twice the size
export const KRUT_FX_SPRITES = {
  // one in the air, a frame for each 15 degrees from straight down by level to straight up
  krutFeather: { frameWidth: 88, frameHeight: 88, frames: 13, ticks: 1, anchorX: 44, anchorY: 44 },
  // quivering, each lean a little less than the last, then still
  krutFeatherStuck: {
    frameWidth: 56,
    frameHeight: 76,
    frames: 5,
    ticks: 4,
    anchorX: 28,
    anchorY: 75,
  },
  // the small ones a standing feather comes apart into, down to the floor at the anchor, and the one he leaves at the
  // end: one swing there and back, then lying, then with the sun running over its tip
  krutPlumes: PLUMES,
  krutPlumesB: PLUMES,
  krutKeepsake: { frameWidth: 72, frameHeight: 52, frames: 20, ticks: 6, anchorX: 36, anchorY: 42 },
  krutShadowSmall: { frameWidth: 18, frameHeight: 5, frames: 1, ticks: 1, anchorX: 9, anchorY: 2 },
  krutShadowClose: { frameWidth: 37, frameHeight: 7, frames: 1, ticks: 1, anchorX: 18, anchorY: 3 },
  krutShadowMiddle: {
    frameWidth: 59,
    frameHeight: 8,
    frames: 1,
    ticks: 1,
    anchorX: 29,
    anchorY: 4,
  },
  krutShadowLarge: { frameWidth: 89, frameHeight: 9, frames: 1, ticks: 1, anchorX: 44, anchorY: 4 },
  // the dark under his talons on a stone, and what his wings sweep off it (pk_court_painted_gale.py), both by the row of its top
  krutPerchShade: { frameWidth: 25, frameHeight: 3, frames: 1, ticks: 1, anchorX: 12, anchorY: 0 },
  krutDustGrit: {
    ...{ frameWidth: 128, frameHeight: 64, frames: 11, ticks: 3 },
    ...{ anchorX: 64, anchorY: 18 },
  },
  // the shade of a feather on its way down: five frames in which it grows, then three that take turns
  krutRainMark: { frameWidth: 31, frameHeight: 12, frames: 8, ticks: 3, anchorX: 15, anchorY: 9 },
  // the sand he sweeps off the paving as he lands, which settles from its ends to the middle
  krutDustGouge: { frameWidth: 91, frameHeight: 8, frames: 6, ticks: 15, anchorX: 45, anchorY: 0 },
  // he himself as the guardian the wall is missing: he closes its hole whole (pk_court_painted_krut.py)
  krutStonePainted: {
    ...{ frameWidth: 74, frameHeight: 87, frames: 1, ticks: 1 },
    ...{ anchorX: 35, anchorY: 87 },
  },
  ...KRUT_WIND_FX_SPRITES,
};
