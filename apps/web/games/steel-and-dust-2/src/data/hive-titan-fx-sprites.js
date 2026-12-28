// what goes with the Hive Titan, all at the hero sprites' density (see FX_SPRITES). His own fire is cut by
// concepts/stages/banteay-chhmar/scripts/bc_hive_titan_fx.py, which prints each size and each flame's mouth
export const HIVE_TITAN_FX_SPRITES = {
  // the low wave of dust a claw sends out: its crest is ahead of its middle
  hiveTitanWave: { frameWidth: 84, frameHeight: 40, frames: 6, ticks: 4, anchorX: 58, anchorY: 38 },
  hiveTitanDust: {
    frameWidth: 200,
    frameHeight: 80,
    frames: 9,
    ticks: 3,
    anchorX: 100,
    anchorY: 77,
  },
  hiveTitanOrb: { frameWidth: 38, frameHeight: 44, frames: 6, ticks: 4, anchorX: 19, anchorY: 28 },
  hiveTitanBurst: {
    frameWidth: 117,
    frameHeight: 92,
    frames: 8,
    ticks: 3,
    anchorX: 58,
    anchorY: 91,
  },
  hiveTitanBead: { frameWidth: 96, frameHeight: 96, frames: 6, ticks: 4, anchorX: 48, anchorY: 48 },
  // the flame of a thruster, by the way it goes: three short ones, then three long ones
  hiveTitanJetDown: {
    frameWidth: 32,
    frameHeight: 94,
    frames: 6,
    ticks: 3,
    anchorX: 16,
    anchorY: 2,
  },
  hiveTitanJetUp: {
    frameWidth: 32,
    frameHeight: 94,
    frames: 6,
    ticks: 3,
    anchorX: 16,
    anchorY: 92,
  },
  hiveTitanJetSide: {
    frameWidth: 94,
    frameHeight: 32,
    frames: 6,
    ticks: 3,
    anchorX: 2,
    anchorY: 16,
  },
  hiveTitanJetLean: {
    frameWidth: 78,
    frameHeight: 77,
    frames: 6,
    ticks: 3,
    anchorX: 11,
    anchorY: 66,
  },
  // he comes apart: the small blasts, the last great one, and four quarter turns of each piece of him
  hiveTitanPop: { frameWidth: 84, frameHeight: 84, frames: 8, ticks: 3, anchorX: 42, anchorY: 42 },
  hiveTitanBlast: {
    frameWidth: 248,
    frameHeight: 248,
    frames: 8,
    ticks: 5,
    anchorX: 124,
    anchorY: 124,
  },
  hiveTitanWreck: {
    frameWidth: 80,
    frameHeight: 80,
    frames: 48,
    ticks: 1,
    anchorX: 40,
    anchorY: 80,
  },
  // at rest, three of the glint of a gong that is ready, four of its swing, spent
  hiveTitanGong: { frameWidth: 66, frameHeight: 66, frames: 9, ticks: 4, anchorX: 33, anchorY: 66 },
};
