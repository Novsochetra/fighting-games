// the painted pieces that go with the Pressure King, cut by concepts/stages/tonle-sap-2/scripts/ts_king_sheet.py at the
// game's own pixels: drawn with `scale: WORLD_SIZE`
export const PRESSURE_KING_FX_SPRITES = {
  // its point at the left
  kingHarpoon: { frameWidth: 35, frameHeight: 25, frames: 1, ticks: 1, anchorX: 0, anchorY: 14 },
  kingCable: { frameWidth: 122, frameHeight: 6, frames: 1, ticks: 1, anchorX: 0, anchorY: 3 },
  // three that fly, and the one about to burst
  kingBomb: { frameWidth: 17, frameHeight: 20, frames: 4, ticks: 1, anchorX: 8, anchorY: 12 },
  // he looks out, runs on two frames and shakes his fist
  kingPilot: { frameWidth: 28, frameHeight: 39, frames: 4, ticks: 1, anchorX: 14, anchorY: 39 },
  kingBubble: { frameWidth: 50, frameHeight: 50, frames: 1, ticks: 1, anchorX: 25, anchorY: 25 },
  // five plates, the smallest last, and a pipe
  kingPlate: { frameWidth: 39, frameHeight: 36, frames: 6, ticks: 1, anchorX: 19, anchorY: 18 },
  kingMoss: { frameWidth: 31, frameHeight: 31, frames: 1, ticks: 1, anchorX: 15, anchorY: 15 },
  // steam out of a joint of the dock, and out of his tanks
  kingSteamColumn: {
    ...{ frameWidth: 72, frameHeight: 144, frames: 6, ticks: 4 },
    ...{ anchorX: 36, anchorY: 143 },
  },
  kingPuff: { frameWidth: 38, frameHeight: 36, frames: 5, ticks: 6, anchorX: 19, anchorY: 18 },
  // it runs to the left, held by the middle of its crest, which is what strikes; its low back trails behind
  kingWave: { frameWidth: 50, frameHeight: 20, frames: 4, ticks: 4, anchorX: 9, anchorY: 19 },
  kingSplash: { frameWidth: 48, frameHeight: 34, frames: 5, ticks: 3, anchorX: 24, anchorY: 33 },
};
