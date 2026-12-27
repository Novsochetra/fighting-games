// what raiders throw on a road with a look of its own for it, on its mission: `shotLook` for a fire pot and its
// flames, `rockLook` for a stone (concepts/stages/preah-khan-kampong-svay/scripts/pk_fx_fire.py, pk_pixellab_stone.py
// and, for the mark, pk_fx_rocks.py).
// The stone and its pieces are at the fighters' density and `whole`, never drawn at a share of it; the flames
// and the mark are a pixel to a world pixel. What it breaks into flies up as high as a head, so it goes `behind`
// the fighters
export const ROAD_SHOT_FX_SPRITES = {
  pkBoulder: {
    frameWidth: 28,
    frameHeight: 28,
    frames: 8,
    ticks: 3,
    anchorX: 14,
    anchorY: 14,
    whole: true,
  },
  pkShards: {
    frameWidth: 144,
    frameHeight: 72,
    frames: 12,
    ticks: 3,
    anchorX: 72,
    anchorY: 70,
    whole: true,
    behind: true,
  },
  pkShard: { frameWidth: 16, frameHeight: 16, frames: 8, ticks: 2, anchorX: 8, anchorY: 15 },
  // three widths, each with its rim dull and then bright
  pkMark: { frameWidth: 37, frameHeight: 7, frames: 6, ticks: 1, anchorX: 18, anchorY: 2 },
  // the bomber's pot in the air, its wick burning back from the way it flies (pk_fx_pot.py)
  pkPot: { frameWidth: 16, frameHeight: 20, frames: 4, ticks: 4, anchorX: 8, anchorY: 14 },
  // four tall tongues, then four low ones
  pkFlame: { frameWidth: 15, frameHeight: 18, frames: 8, ticks: 5, anchorX: 7, anchorY: 17 },
  // water where a crane's load falls in and where a stone breaks in it (pk_fx_splash.py), its surface at the anchor
  pkSplash: { frameWidth: 104, frameHeight: 42, frames: 8, ticks: 4, anchorX: 52, anchorY: 34 },
  pkPlop: { frameWidth: 62, frameHeight: 36, frames: 6, ticks: 4, anchorX: 31, anchorY: 30 },
  // what a body throws up in the evening moat (pk_moat_painted_splash.py)
  pkMoatSplash: { frameWidth: 78, frameHeight: 99, frames: 7, ticks: 3, anchorX: 39, anchorY: 96 },
  // the same two in the galleries' brown water
  pkSplashBrown: {
    frameWidth: 104,
    frameHeight: 42,
    frames: 8,
    ticks: 4,
    anchorX: 52,
    anchorY: 34,
  },
  pkPlopBrown: { frameWidth: 62, frameHeight: 36, frames: 6, ticks: 4, anchorX: 31, anchorY: 30 },
  // and the roller's stone going to pieces in their brown dust
  pkShardsBrown: {
    frameWidth: 144,
    frameHeight: 72,
    frames: 12,
    ticks: 3,
    anchorX: 72,
    anchorY: 70,
    whole: true,
    behind: true,
  },
  pkEmber: { frameWidth: 13, frameHeight: 3, frames: 2, ticks: 1, anchorX: 6, anchorY: 1 },
  // a raider's knife in the eight turns of its flight, its point ahead first (np_crew_knife.py in
  // concepts/stages/neak-pean/scripts)
  npKnife: { frameWidth: 26, frameHeight: 26, frames: 8, ticks: 2, anchorX: 13, anchorY: 13 },
  // the three reeds a diver breathes through there (np_crew_reed.py): each alone, then with his bubbles
  npReed: { frameWidth: 40, frameHeight: 36, frames: 24, ticks: 9, anchorX: 20, anchorY: 29 },
};
