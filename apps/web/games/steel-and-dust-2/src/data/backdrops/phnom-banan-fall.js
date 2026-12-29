// the diggers' planks give way: down out of the Shrine Cave's cream folds, through the bats' dark, to
// the island of rubble in the Deep; drawn by concepts/stages/phnom-banan/scripts/pb_rides.py fall

// the way down stands with its middle, 296 of the picture's columns in, under the heroes all the way
const WALL_X = -236;
// its first rows are behind the cave's own ground, and show in the hole the planks leave
const HIDDEN = 48;
const DEPTH = 900;
const JOIN_ROWS = 34;

export const PB_FALL = {
  carrier: {
    name: 'ride/pb-fall-planks',
    top: 8,
    braced: 'ride/pb-fall-planks-sagging',
    frames: [{ at: 1e-6, name: 'ride/pb-fall-planks-gone' }],
    slabs: 0,
  },
  hole: 'ride/pb-fall-hole',
  holeAlone: true,
  holeLight: false,
  cue: 'dust',
  // what goes down with them, what flies up past them and the light that comes, in ticks since the
  // planks went
  show: {
    kind: 'darkFall',
    slits: 'ride-slits',
    ring: { name: 'ride-ring', steps: 16, row: 188, ticks: [14, 126] },
    glow: { name: 'ride-cold', ticks: [30, 112], most: 0.6 },
    // by the row of the screen the Deep has come up to
    flash: { peak: 118, gone: 0, most: 0.34 },
    bats: [34, 96],
  },
  shaft: {
    height: DEPTH,
    seams: false,
    layers: [
      { name: 'ride/pb-fall-wall', x: WALL_X, from: -HIDDEN, drifts: 1 },
      // a brow of rock before the wall's joint with the cave's own picture
      { name: 'ride/pb-fall-brow', x: WALL_X, from: -16, drifts: 1, front: true },
      // the Deep's roof ends ragged on the wall, before it, so no ruled line parts them
      { name: 'ride/dp-join-fall', x: -300, from: DEPTH - JOIN_ROWS, drifts: 1, join: true },
    ],
  },
};

// the ragged end of the way down, hung in the Deep's roof over the island
export const PB_FALL_DRESS = {
  'pb-fall-mouth': { file: 'ride/pb-fall-mouth', behind: true },
};

export const PB_FALL_FX = ['ride-boards', 'ride-stones', 'ride-ring', 'ride-cold', 'ride-slits'];
