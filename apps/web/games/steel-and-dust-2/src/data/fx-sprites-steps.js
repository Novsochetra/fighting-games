// the dust of a ride over a dry bed, of feet and of who falls, and what the beasts throw on the ground
// (concepts/stages/preah-khan-kampong-svay/scripts: who walks, leaps and falls pk_pixellab_feet.py, hooves, wheels and
// spills pk_dust_painted.py, the elephant's dust pk_pixellab_stone_dust.py, the devil pk_pixellab_devil.py, the shades
// pk_fx_steps.py): a pixel to a world pixel, so they are drawn at twice the size
import { GOODS_PIECES_SPRITE } from './goods-pieces.js';

const LEAP = { frameWidth: 64, frameHeight: 12, frames: 6, ticks: 4, anchorX: 32, anchorY: 11 };
const FALL = { frameWidth: 92, frameHeight: 16, frames: 6, ticks: 4, anchorX: 46, anchorY: 15 };
const HEEL = { frameWidth: 36, frameHeight: 10, frames: 5, ticks: 4, anchorX: 18, anchorY: 9 };
const SPILL = { frameWidth: 16, frameHeight: 44, frames: 7, ticks: 4, anchorX: 8, anchorY: 0 };
export const STEP_FX_SPRITES = {
  goodsPieces: GOODS_PIECES_SPRITE,
  pkStepPuff: { frameWidth: 100, frameHeight: 22, frames: 9, ticks: 4, anchorX: 50, anchorY: 21 },
  pkHoofPuff: { frameWidth: 44, frameHeight: 12, frames: 7, ticks: 4, anchorX: 22, anchorY: 11 },
  // it lies back from the wheel that raises it
  pkWheelDust: { frameWidth: 44, frameHeight: 12, frames: 8, ticks: 5, anchorX: 34, anchorY: 11 },
  pkLeapPuff: LEAP,
  pkLeapPuffStone: LEAP,
  pkFallPuff: FALL,
  pkFallPuffStone: FALL,
  pkHeelPuff: HEEL,
  pkHeelPuffLeft: HEEL,
  pkHeelPuffStone: HEEL,
  pkHeelPuffStoneLeft: HEEL,
  // what runs over an edge: it hangs from it
  pkSpill: SPILL,
  pkSpillStone: SPILL,
  // a raider under the earth, that earth thrown open as he comes up, and what a hero throws up who falls on the
  // lake's bed (pk_pixellab_earth.py)
  pkMound: { frameWidth: 72, frameHeight: 26, frames: 8, ticks: 4, anchorX: 36, anchorY: 24 },
  pkMoundBurst: {
    frameWidth: 112,
    frameHeight: 72,
    frames: 16,
    ticks: 2,
    anchorX: 56,
    anchorY: 70,
  },
  pkBedBurst: { frameWidth: 112, frameHeight: 56, frames: 16, ticks: 2, anchorX: 56, anchorY: 52 },
  // on the open bed, and on a laid road
  pkBullShade: { frameWidth: 124, frameHeight: 6, frames: 2, ticks: 1, anchorX: 0, anchorY: 0 },
  pkCartShade: { frameWidth: 124, frameHeight: 5, frames: 2, ticks: 1, anchorX: 0, anchorY: 0 },
  // the baray's dust devil, and the dust it drags before those it passes
  bedDevil: {
    frameWidth: 80,
    frameHeight: 128,
    frames: 24,
    ticks: 6,
    anchorX: 40,
    anchorY: 126,
  },
  bedDevilNear: {
    frameWidth: 88,
    frameHeight: 14,
    frames: 8,
    ticks: 5,
    anchorX: 24,
    anchorY: 13,
  },
};
