import { GREAT, SITES } from './plan.js';

// The bulk of each temple, a little smaller than its mesh, as part of the land itself. The mesh
// hides it, but it is what the moats mirror, what throws the shadows and what is seen from afar.
const TEMPLE = GREAT.x - SITES[0].x;

// floor: half width x, half width z, height. ring: the same, for a gallery 6 m wide on that line.
// spire: x, z, radius, foot, top.
const MASSES = {
  great: {
    x: TEMPLE,
    floors: [
      [216, 196, 6.7],
      [132, 120, 24.6],
      [72, 72, 39],
      [66, 66, 55],
      [54, 54, 72],
      [18, 18, 80],
    ],
    rings: [
      [204, 186, 21],
      [126, 114, 36],
      [48, 48, 80],
    ],
    spires: [
      [0, 0, 20, 79, 190],
      [48, 48, 15, 72, 149],
      [-48, 48, 15, 72, 149],
      [48, -48, 15, 72, 149],
      [-48, -48, 15, 72, 149],
      [126, 114, 14, 24, 82],
      [-126, 114, 14, 24, 82],
      [126, -114, 14, 24, 82],
      [-126, -114, 14, 24, 82],
      [-534 - TEMPLE, 0, 16, 4, 48],
      [-534 - TEMPLE, 54, 14, 4, 40],
      [-534 - TEMPLE, -54, 14, 4, 40],
    ],
  },
  faces: {
    x: 0,
    floors: [
      [96, 84, 4.6],
      [54, 48, 14.6],
      [30, 30, 25],
    ],
    rings: [[90, 78, 14]],
    spires: [
      [0, 0, 14, 25, 76],
      [0, 47, 8, 13, 46],
      [0, -47, 8, 13, 46],
      [48, 15, 8, 13, 46],
      [48, -15, 8, 13, 46],
      [-48, 15, 8, 13, 46],
      [-48, -15, 8, 13, 46],
    ],
  },
  pyramid: {
    x: 0,
    floors: [
      [48, 48, 7],
      [36, 36, 16],
      [24, 24, 32],
    ],
    rings: [],
    spires: [
      [0, 0, 12, 32, 72],
      [18, 18, 10, 30, 55],
      [-18, 18, 10, 30, 55],
      [18, -18, 10, 30, 55],
      [-18, -18, 10, 30, 55],
    ],
  },
  pyramidHigh: {
    x: 0,
    floors: [
      [54, 54, 8],
      [42, 42, 26],
      [30, 30, 40],
      [12, 12, 63],
    ],
    rings: [],
    spires: [[0, 0, 14, 62, 104]],
  },
  trio: {
    x: 0,
    floors: [
      [48, 42, 1.7],
      [12, 30, 5],
    ],
    rings: [],
    spires: [
      [-12, 0, 12, 5, 44],
      [-12, 24, 10, 5, 36],
      [-12, -24, 10, 5, 36],
    ],
  },
  jungle: { x: 0, floors: [[72, 60, 1]], rings: [[72, 60, 11]], spires: [[0, 0, 14, 1, 38]] },
  ruin: { x: 0, floors: [], rings: [], spires: [[0, 0, 11, 0, 27]] },
  lake: { x: 0, floors: [[24, 24, 5]], rings: [], spires: [[0, 0, 11, 5, 40]] },
};

const depthIn = (halfX, halfZ, x, deep) => Math.min(halfX - Math.abs(x), halfZ - Math.abs(deep));

function spireAt([middleX, middleZ, radius, foot, top], x, deep) {
  const gapX = x - middleX;
  const gapZ = deep - middleZ;
  const near = 1 - Math.sqrt(gapX * gapX + gapZ * gapZ) / radius;

  return near > 0 ? foot + (top - foot) * near : 0;
}

export function massAt(kind, x, deep) {
  const mass = MASSES[kind];
  const left = x - mass.x;
  let highest = 0;

  for (const [halfX, halfZ, tall] of mass.floors) {
    if (depthIn(halfX, halfZ, left, deep) >= 0) {
      highest = Math.max(highest, tall);
    }
  }

  for (const [halfX, halfZ, tall] of mass.rings) {
    if (Math.abs(depthIn(halfX, halfZ, left, deep)) < 3) {
      highest = Math.max(highest, tall);
    }
  }

  for (const spire of mass.spires) {
    highest = Math.max(highest, spireAt(spire, left, deep));
  }

  return highest;
}
