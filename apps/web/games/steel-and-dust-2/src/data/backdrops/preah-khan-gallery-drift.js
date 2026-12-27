// what never stands still in the galleries: water, grit, smoke, the birds over the tower
const still = { drift: 1, tileWidth: 4000, ride: false };

const drips = (spots) => ({
  ...{ kind: 'trickle', plane: 'back', drops: true, color: 'hallDrips', ...still },
  emitters: spots.map(([x, y]) => ({ x, y, fall: 197 - y })),
});

// off the crown of each arch over the water, and off the split
const DRIPS = [
  [56, 152],
  [489, 152],
  [752, 157],
  [848, 160],
];

// dust runs off the vault's broken edge, out of the joints of the plug and from under the lowest stones of both weak slabs:
// what is about to fall says so, till it has fallen
const GRIT = {
  ...{ kind: 'trickle', sifts: 'sand', plane: 'front', color: 'roofGrit', fromSlabs: true },
  emitters: [
    { x: 114, y: 69, fall: 67 },
    { x: 194, y: 74, fall: 76 },
    { x: 477, y: 138, fall: 52 },
    { x: 492, y: 138, fall: 52 },
    { x: 549, y: 153, fall: 37 },
    { x: 568, y: 154, fall: 36 },
  ],
  ...still,
};

const RINGS = {
  ...{ kind: 'puddleRings', plane: 'front', ride: false, color: 'poolRings' },
  spots: DRIPS.map(([x]) => ({ x, y: 198 })),
};

// what is left of the light in the split, broken on the water before it
const EMBERS = {
  ...{ kind: 'glints', onWater: true, stays: true, plane: 'front' },
  ...{ drift: 1, ride: false, seed: 512 },
  ...{ left: 512, span: 34, count: 8, top: 198, bottom: 204 },
};

// off the oil cups before the last tower
const CUP_SMOKE = {
  ...{ kind: 'smoke', plane: 'wall', lean: -0.5, ...still },
  emitters: [{ x: 1034, y: 150 }],
};

const KITES = {
  ...{ kind: 'vultures', plane: 'back', count: 3, x: 430, y: 74, radius: 58, turn: 0.007 },
  drift: 0.4,
};

export const GALLERY_DRIFT = [KITES, CUP_SMOKE, drips(DRIPS), RINGS, GRIT, EMBERS];
