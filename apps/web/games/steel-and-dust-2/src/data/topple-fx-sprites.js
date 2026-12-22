// what a falling tower or tree throws up (assets/sprites/fx/), drawn at the scenery's pixels: brick
// dust and startled doves (sp_topples.py), and the Dry Forest's dead tree's straw dust
// (sp_zone_forest_dust.py)
export const TOPPLE_FX_SPRITES = {
  toppleDust: { frameWidth: 96, frameHeight: 96, frames: 12, ticks: 4, anchorX: 48, anchorY: 90 },
  toppleRoll: { frameWidth: 96, frameHeight: 40, frames: 12, ticks: 4, anchorX: 48, anchorY: 36 },
  toppleDoves: {
    frameWidth: 170,
    frameHeight: 104,
    frames: 14,
    ticks: 3,
    anchorX: 76,
    anchorY: 96,
  },
  deadwoodPlume: {
    frameWidth: 112,
    frameHeight: 104,
    frames: 11,
    ticks: 5,
    anchorX: 52,
    anchorY: 98,
  },
  deadwoodPuff: { frameWidth: 72, frameHeight: 56, frames: 11, ticks: 4, anchorX: 36, anchorY: 51 },
  deadwoodWisp: { frameWidth: 64, frameHeight: 28, frames: 11, ticks: 4, anchorX: 30, anchorY: 24 },
};
