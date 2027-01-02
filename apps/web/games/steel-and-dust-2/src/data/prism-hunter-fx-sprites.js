// the Prism Hunter's loose things, cut from his paintings (concepts/stages/phnom-kulen-2/scripts/pk_hunter_sheet.py)
const THINGS = {
  // as the three hang beside him in the paintings, then one that flies: its face, half turned, its edge, and cracked
  hunterMirrors: { frameWidth: 36, frameHeight: 54, frames: 7, ticks: 1, anchorX: 18, anchorY: 27 },
  // it points down, its point on the anchor
  hunterDart: { frameWidth: 28, frameHeight: 48, frames: 1, ticks: 1, anchorX: 14, anchorY: 45 },
  hunterPlates: { frameWidth: 84, frameHeight: 42, frames: 3, ticks: 1, anchorX: 42, anchorY: 21 },
};

// his light and the crystal it turns to, cut from paintings (concepts/stages/phnom-kulen-2/scripts/pk_hunter_crystal.py),
// all of it going right
const CRYSTAL = {
  // four of them, fully grown; then the floor that cracks before one comes, what it throws up, and how it breaks
  hunterCrystal: {
    ...{ frameWidth: 110, frameHeight: 202, frames: 4 },
    ...{ ticks: 1, anchorX: 56, anchorY: 200 },
  },
  hunterCrack: {
    ...{ frameWidth: 67, frameHeight: 69, frames: 6 },
    ...{ ticks: 1, anchorX: 26, anchorY: 67 },
  },
  hunterEruption: {
    ...{ frameWidth: 84, frameHeight: 109, frames: 5 },
    ...{ ticks: 4, anchorX: 41, anchorY: 107 },
  },
  hunterCrystalBreaks: {
    ...{ frameWidth: 76, frameHeight: 194, frames: 4 },
    ...{ ticks: 5, anchorX: 38, anchorY: 192 },
  },
  // half open and wide open behind his back, its heart on the anchor, and how his cry bursts it
  hunterFan: {
    ...{ frameWidth: 188, frameHeight: 156, frames: 2 },
    ...{ ticks: 1, anchorX: 86, anchorY: 148 },
  },
  hunterCry: {
    ...{ frameWidth: 190, frameHeight: 182, frames: 2 },
    ...{ ticks: 8, anchorX: 94, anchorY: 173 },
  },
  // where his lance or a dart goes into the floor, where he lands, and the wave that runs from there
  hunterStab: {
    ...{ frameWidth: 76, frameHeight: 112, frames: 5 },
    ...{ ticks: 5, anchorX: 38, anchorY: 110 },
  },
  hunterLands: {
    ...{ frameWidth: 184, frameHeight: 96, frames: 4 },
    ...{ ticks: 7, anchorX: 92, anchorY: 94 },
  },
  hunterDust: {
    ...{ frameWidth: 116, frameHeight: 78, frames: 6 },
    ...{ ticks: 4, anchorX: 76, anchorY: 76 },
  },
  hunterShatter: {
    ...{ frameWidth: 62, frameHeight: 99, frames: 5 },
    ...{ ticks: 4, anchorX: 28, anchorY: 50 },
  },
};

const LIGHT = {
  // strips that run on without end (src/render/fx/prism-hunter-runs.js)
  hunterBeam: {
    ...{ frameWidth: 372, frameHeight: 64, frames: 5 },
    ...{ ticks: 1, anchorX: 0, anchorY: 34 },
  },
  hunterBeamDown: {
    ...{ frameWidth: 64, frameHeight: 372, frames: 5 },
    ...{ ticks: 1, anchorX: 30, anchorY: 0 },
  },
  // by how near the shot is
  hunterCharge: {
    ...{ frameWidth: 90, frameHeight: 70, frames: 6 },
    ...{ ticks: 1, anchorX: 59, anchorY: 35 },
  },
  // three frames of the burst, then two that burn by turns
  hunterMuzzle: {
    ...{ frameWidth: 92, frameHeight: 75, frames: 5 },
    ...{ ticks: 3, anchorX: 10, anchorY: 39 },
  },
  hunterSplash: {
    ...{ frameWidth: 82, frameHeight: 82, frames: 3 },
    ...{ ticks: 3, anchorX: 36, anchorY: 43 },
  },
  hunterScorch: {
    ...{ frameWidth: 92, frameHeight: 54, frames: 2 },
    ...{ ticks: 4, anchorX: 47, anchorY: 52 },
  },
  // round a mirror that can be struck
  hunterShine: {
    ...{ frameWidth: 84, frameHeight: 120, frames: 4 },
    ...{ ticks: 5, anchorX: 43, anchorY: 60 },
  },
  // out of his open chest as he kneels
  hunterLeak: {
    ...{ frameWidth: 87, frameHeight: 198, frames: 4 },
    ...{ ticks: 6, anchorX: 40, anchorY: 190 },
  },
  hunterThrust: {
    ...{ frameWidth: 188, frameHeight: 73, frames: 4 },
    ...{ ticks: 3, anchorX: 172, anchorY: 35 },
  },
};

export const PRISM_HUNTER_FX_SPRITES = { ...THINGS, ...CRYSTAL, ...LIGHT };
