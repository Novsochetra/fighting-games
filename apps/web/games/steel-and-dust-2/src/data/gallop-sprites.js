import { GALLOP_HORSE_SPRITES } from './gallop-horse-sprites.js';
import { GALLOP_LIGHT_SPRITES } from './gallop-light.js';
import { GALLOP_PEOPLE_SPRITES } from './gallop-people.js';
import { GALLOP_WATER_SPRITES } from './gallop-water-sprites.js';

// what the Gallop is drawn with (concepts/stages/neak-pean/scripts/np_gallop_horse.py and
// np_gallop_small.py), two of its pixels to one of the road's but for the passing trees; Balaha is in
// gallop-horse-sprites.js, the water and who is in it in gallop-water-sprites.js
export const GALLOP_SPRITES = {
  ...GALLOP_WATER_SPRITES,
  ...GALLOP_LIGHT_SPRITES,
  ...GALLOP_PEOPLE_SPRITES,
  ...GALLOP_HORSE_SPRITES,
  // held at its middle, on the row the water stands at
  npBuffalo: {
    file: 'np-buffalo.png',
    frameWidth: 138,
    frameHeight: 90,
    frames: 4,
    anchorX: 69,
    anchorY: 47,
    density: 2,
  },
  // the rope from the raft's bow to the loop round his neck, one for each of his strokes, held as he is
  // (np_gallop_tow.py)
  npTow: {
    file: 'np-tow.png',
    frameWidth: 140,
    frameHeight: 56,
    frames: 4,
    anchorX: 112,
    anchorY: 40,
    density: 2,
  },
  // let go, he turns about by his chest: his head round to us first, then all of him, then the same
  // seen from the other side (np_gallop_buffalo.py)
  npBuffaloTurn: {
    file: 'np-buffalo-turn.png',
    frameWidth: 138,
    frameHeight: 90,
    frames: 4,
    anchorX: 69,
    anchorY: 47,
    density: 2,
  },
  // standing, crouched, wings up, level and down, gliding
  npEgrets: {
    file: 'np-egrets.png',
    frameWidth: 68,
    frameHeight: 60,
    frames: 6,
    anchorX: 36,
    anchorY: 56,
    density: 2,
  },
  npEgretsFar: {
    file: 'np-egrets-far.png',
    frameWidth: 42,
    frameHeight: 38,
    frames: 6,
    anchorX: 22,
    anchorY: 35,
    density: 2,
  },
  npMarigolds: {
    file: 'np-marigolds.png',
    frameWidth: 9,
    frameHeight: 9,
    // six open flowers, then two that have wilted
    frames: 8,
    anchorX: 4,
    anchorY: 4,
    density: 2,
  },
  npRaftLamp: {
    file: 'np-raft-lamp.png',
    frameWidth: 26,
    frameHeight: 40,
    frames: 8,
    anchorX: 13,
    anchorY: 0,
    density: 2,
  },
  npGift: {
    file: 'np-gift.png',
    frameWidth: 32,
    frameHeight: 32,
    frames: 4,
    anchorX: 16,
    anchorY: 16,
    density: 2,
  },
  npSandbar: {
    file: 'np-sandbar.png',
    frameWidth: 415,
    frameHeight: 114,
    anchorX: 0,
    anchorY: 94,
    density: 2,
  },
  // the drowned tree that leans over the raft, held at its limb's tip and the row its foot is in the
  // water on; its roots go on under it (np_gallop_limb.py)
  npLimb: {
    file: 'np-limb.png',
    frameWidth: 364,
    frameHeight: 230,
    frames: 1,
    anchorX: 0,
    anchorY: 214,
    density: 2,
  },
  // the diver breaking the lake twice, then hauling himself up over the raft's edge, held at the row
  // his hands lie on (np_gallop_climb.py)
  npClimb: {
    file: 'np-climb.png',
    frameWidth: 124,
    frameHeight: 132,
    frames: 5,
    anchorX: 60,
    anchorY: 48,
    density: 2,
  },
  // the trees that pass while the island comes nearer (np_gallop_covers.py)
  npCovers: {
    file: 'np-covers.png',
    frameWidth: 264,
    frameHeight: 176,
    frames: 2,
    anchorX: 132,
    anchorY: 175,
  },
};
