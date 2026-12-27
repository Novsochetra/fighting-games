// Blue Tiger's own effect strips, in assets/sprites/fx/, laid out as FX_SPRITES's; each name starts
// with `bluetiger`: the burst where a blow lands and the bigger one of his ultimate, his nunchaku
// thrown in a ring of fire (it lights up, turns for five frames, then goes out), the cyclone of blue
// fire his chain whips up (it grows for five frames, then turns), the blast it goes up in, and the
// nunchaku as the weapon box shows it
export const BLUETIGER_HEAVY_FX_SPRITES = {
  bluetigerBlow: { frameWidth: 40, frameHeight: 40, frames: 3, ticks: 3, anchorX: 20, anchorY: 20 },
  bluetigerBlast: {
    frameWidth: 60,
    frameHeight: 60,
    frames: 3,
    ticks: 3,
    anchorX: 30,
    anchorY: 30,
  },
  bluetigerThrown: {
    frameWidth: 128,
    frameHeight: 128,
    frames: 7,
    ticks: 2,
    anchorX: 64,
    anchorY: 64,
  },
  bluetigerCyclone: {
    frameWidth: 384,
    frameHeight: 432,
    frames: 9,
    ticks: 3,
    anchorX: 190,
    anchorY: 428,
  },
  bluetigerBoom: {
    frameWidth: 512,
    frameHeight: 384,
    frames: 4,
    ticks: 5,
    anchorX: 256,
    anchorY: 380,
  },
  bluetigerNunchaku: {
    frameWidth: 30,
    frameHeight: 30,
    frames: 1,
    ticks: 1,
    anchorX: 15,
    anchorY: 15,
  },
};
