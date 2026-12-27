// the wind of Krut's wings and the dust it lifts, cut from the painted storms, dust devil and wisps of sand
// (concepts/stages/preah-khan-kampong-svay/scripts: pk_court_painted_gale.py, pk_pixellab_devil.py, pk_krut_painted_wind.py),
// a pixel to a world pixel, so they are drawn at twice the size
const WAKE = { frameWidth: 72, frameHeight: 24, frames: 9, ticks: 4, anchorX: 36, anchorY: 23 };
// low tongues that lie on the floor, none as high as a hero's knee
const GUST = { frameWidth: 124, frameHeight: 14, frames: 9, ticks: 3, anchorY: 13 };
const CREST = { frameWidth: 48, frameHeight: 20, frames: 6, ticks: 2, anchorY: 19 };
const BLOWN = { frames: 6, ticks: 4, anchorX: 0 };
const DEVIL = {
  ...{ frameWidth: 80, frameHeight: 128, anchorX: 40, anchorY: 126 },
  ...{ frames: 20, ticks: 5 },
};

export const KRUT_WIND_FX_SPRITES = {
  // the tongues of dust a beat of the gale throws ahead of him and behind him, from the middle of his body, and the
  // ones a blow of his one wing drives ahead of its tip
  krutDustBow: { ...BLOWN, frameWidth: 152, frameHeight: 72, anchorY: 32 },
  krutDustBowThin: { ...BLOWN, frameWidth: 100, frameHeight: 56, anchorY: 27 },
  krutDustStroke: { ...BLOWN, frameWidth: 112, frameHeight: 68, anchorY: 34 },
  // the two pillars of the gale
  krutDustDevil: DEVIL,
  krutDustDevilB: DEVIL,
  // what a pass and a drop tear from the edges of his wings
  krutPassStreak: {
    frameWidth: 150,
    frameHeight: 20,
    frames: 3,
    ticks: 3,
    anchorX: 147,
    anchorY: 10,
  },
  krutFallStreak: {
    frameWidth: 104,
    frameHeight: 92,
    frames: 3,
    ticks: 3,
    anchorX: 52,
    anchorY: 91,
  },
  // the wall of dust that runs out from where he lands, and the front of it, a strip for each way it runs, its head a
  // little ahead of the wave's middle
  krutDustRing: {
    frameWidth: 244,
    frameHeight: 58,
    frames: 13,
    ticks: 4,
    anchorX: 122,
    anchorY: 57,
  },
  krutDustCrest: { ...CREST, anchorX: 34 },
  krutDustCrestLeft: { ...CREST, anchorX: 14 },
  // a heap of the wake a pass lifts off the floor, in two looks, and the sheet a stroke of his wings drives before
  // him from the anchor on, each for the way he goes
  krutDustWake: WAKE,
  krutDustWakeB: WAKE,
  krutDustWakeLeft: WAKE,
  krutDustWakeBLeft: WAKE,
  krutDustGust: { ...GUST, anchorX: 22 },
  krutDustGustLeft: { ...GUST, anchorX: 102 },
};
