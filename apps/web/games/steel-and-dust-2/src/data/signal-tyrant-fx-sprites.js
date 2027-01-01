// what the Signal Tyrant fires and calls up (concepts/stages/banteay-srei-28/scripts/tyrant_sheet.py), at the hero
// sprites' resolution. They are painted going left
export const SIGNAL_TYRANT_FX_SPRITES = {
  // its head lies on the anchor, its tail grows behind it
  tyrantBolt: { frameWidth: 152, frameHeight: 63, frames: 4, ticks: 3, anchorX: 30, anchorY: 31 },
  tyrantBurst: { frameWidth: 139, frameHeight: 96, frames: 4, ticks: 4, anchorX: 69, anchorY: 48 },
  // running, strong at first, then dying down with what it tore loose behind it
  tyrantWave: { frameWidth: 143, frameHeight: 44, frames: 4, ticks: 4, anchorX: 62, anchorY: 43 },
  tyrantKnot: { frameWidth: 76, frameHeight: 72, frames: 3, ticks: 6, anchorX: 38, anchorY: 36 },
};
