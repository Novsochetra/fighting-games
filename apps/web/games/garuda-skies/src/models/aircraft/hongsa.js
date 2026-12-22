import { PART, SKIN } from '../materials.js';
import { createMeshBuilder } from '../mesh-builder.js';
import { addBlade, addBody, addCanopy, addDuct, addNozzle, addRails, capBody } from './parts.js';

const RAILS = [
  [-5.2, -0.56, -3.6],
  [5.2, -0.56, -3.6],
  [-3.4, -0.54, -2.1],
  [3.4, -0.54, -2.1],
];
const NOZZLES = [
  { x: -0.74, place: -5.9, radius: 0.7, long: 1.9 },
  { x: 0.74, place: -5.9, radius: 0.7, long: 1.9 },
];

function addHull(mesh) {
  const slices = [
    [9.6, 0.02, -0.06, -0.1, SKIN.dome],
    [8.2, 0.36, 0.2, -0.42, SKIN.dome],
    [6.4, 0.68, 0.52, -0.66],
    [3.8, 0.98, 0.86, -0.8],
    [0.6, 1.2, 1.04, -0.84],
    [-3, 1.5, 0.96, -0.8],
    [-6, 1.5, 0.76, -0.72],
  ];
  addBody(mesh, slices);
  capBody(mesh, slices[slices.length - 1], SKIN.metal);

  addBody(mesh, [
    [1.4, 0.5, 1.5, 0.4],
    [-1.8, 0.42, 1.36, 0.4],
    [-5.2, 0.14, 0.7, 0.3],
  ]);
  addCanopy(mesh, [
    [6.8, 0.12, 0.6, 0.3],
    [5.7, 0.54, 1.36, 0.3],
    [4.1, 0.68, 1.84, 0.3],
    [2.5, 0.6, 1.72, 0.3],
    [1, 0.3, 1.36, 0.3],
  ]);
  addDuct(
    mesh,
    1,
    [
      [3.2, -0.9, 0.9, -0.62, -1.5, SKIN.second],
      [2, -0.95, 0.95, -0.6, -1.55],
      [-1.4, -0.95, 0.95, -0.6, -1.4],
      [-5, -0.8, 0.8, -0.5, -0.8],
    ],
    0.6,
  );
}

function addSurfaces(mesh, side) {
  addBlade(mesh, side, {
    stations: [
      [[1.1, 0.1, 2.4], [1.1, 0.1, -5.6], 0.56, [SKIN.second, SKIN.camo]],
      [[3.2, 0.05, -1], [3.2, 0.05, -5.3], 0.42, [SKIN.second, SKIN.camo]],
      [[7.8, -0.3, -4.8], [7.8, -0.3, -6], 0.16],
    ],
    part: PART.wing,
  });
  addBlade(mesh, side, {
    stations: [
      [[0.8, 0.6, 5.1], [0.8, 0.6, 2.9], 0.28, [SKIN.camo]],
      [[3.2, 1.2, 3], [3.2, 1.2, 1.9], 0.18, [SKIN.accent]],
      [[4, 1.4, 2.3], [4, 1.4, 1.6], 0.14],
    ],
    part: PART.fin,
  });
}

function addTail(mesh, side) {
  const lean = 0.9;
  const at = (rise, place) => [1.5 + rise * lean, 0.45 + rise, place];
  const length = Math.hypot(1, lean);

  addBlade(mesh, side, {
    stations: [
      [at(0, -2.8), at(0, -6.6), 0.36, [SKIN.camo]],
      [at(2, -5.2), at(2, -7.2), 0.26, [SKIN.accent]],
      [at(2.8, -6.1), at(2.8, -7.5), 0.2],
    ],
    lift: [1 / length, -lean / length, 0],
    part: PART.fin,
  });
}

function build() {
  const mesh = createMeshBuilder();
  addHull(mesh);

  for (const side of [-1, 1]) {
    addSurfaces(mesh, side);
    addTail(mesh, side);
  }

  NOZZLES.forEach((nozzle) => addNozzle(mesh, nozzle));
  addRails(mesh, RAILS);

  return mesh.finish();
}

export const hongsa = {
  build,
  rails: RAILS,
  plumes: NOZZLES.map(({ x, radius }) => ({ x, y: 0, place: -7.6, radius: radius * 0.62 })),
  tips: [
    [-7.8, -0.3, -5.8],
    [7.8, -0.3, -5.8],
  ],
  gun: [0.95, 0.2, 5.4],
  eye: [0, 1.4, 4.1],
};
