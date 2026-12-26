// what raiders throw on a road with a look of its own for it (`shotLook` on its mission,
// concepts/stages/preah-khan-kampong-svay/scripts/pk_fx_pot.py and pk_fx_fire.py): the pot at the
// fighters' density, the flames a pixel to a world pixel
export const ROAD_SHOT_FX_SPRITES = {
  // the bomber's pot in the air, its wick burning back from the way it flies
  pkPot: { frameWidth: 16, frameHeight: 20, frames: 4, ticks: 4, anchorX: 8, anchorY: 14 },
  // four tall tongues, then four low ones
  pkFlame: { frameWidth: 15, frameHeight: 18, frames: 8, ticks: 5, anchorX: 7, anchorY: 17 },
  pkEmber: { frameWidth: 13, frameHeight: 3, frames: 2, ticks: 1, anchorX: 6, anchorY: 1 },
};
