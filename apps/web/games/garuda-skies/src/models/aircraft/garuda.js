import { PART, SKIN } from '../materials.js';
import { createMeshBuilder } from '../mesh-builder.js';
import { addBlade, addBody, addCanopy, addDuct, addNozzle, addRails, capBody } from './parts.js';

const RAILS = [
  [-4.6, -0.36, 0],
  [4.6, -0.36, 0],
  [-2.9, -0.46, -1.6],
  [2.9, -0.46, -1.6],
];
const NOZZLES = [
  { x: -0.74, place: -6.6, radius: 0.68, long: 2.2 },
  { x: 0.74, place: -6.6, radius: 0.68, long: 2.2 },
];

function addHull(mesh) {
  const slices = [
    [11.6, 0.02, 0.02, -0.02, SKIN.dome],
    [9.6, 0.28, 0.22, -0.28, SKIN.dome],
    [7.8, 0.5, 0.42, -0.46, SKIN.accent],
    [6.4, 0.64, 0.58, -0.58, SKIN.white],
    [1.2, 0.92, 0.9, -0.82, SKIN.white],
    [-3, 1.24, 0.92, -0.84, SKIN.white],
    [-6.7, 1.34, 0.74, -0.68],
  ];
  addBody(mesh, slices);
  capBody(mesh, slices[slices.length - 1], SKIN.metal);

  addBody(mesh, [
    [2.6, 0.36, 1.36, 0.4, SKIN.accent],
    [-1.6, 0.4, 1.3, 0.4, SKIN.accent],
    [-6.9, 0.2, 0.8, 0.3],
  ]);
  addCanopy(mesh, [
    [7.4, 0.06, 0.46, 0.3],
    [5, 0.48, 1.56, 0.3],
    [2, 0.3, 1.24, 0.3],
  ]);
}

function addIntakeAndTailplane(mesh, side) {
  addDuct(
    mesh,
    side,
    [
      [3.6, 0.5, 1.42, 0.55, -0.66, SKIN.dome],
      [2.4, 0.5, 1.5, 0.6, -0.72, SKIN.second],
      [-3, 0.5, 1.5, 0.62, -0.7, SKIN.second],
      [-6.4, 0.5, 1.36, 0.5, -0.5],
    ],
    0.8,
  );
  addBlade(mesh, side, {
    stations: [
      [[1.3, -0.1, -5.7], [1.3, -0.1, -8.2], 0.34, [SKIN.camo]],
      [[3.3, -0.16, -7.2], [3.3, -0.16, -8.8], 0.22, [SKIN.accent]],
      [[4.3, -0.2, -8], [4.3, -0.2, -9.1], 0.14],
    ],
    part: PART.tail,
  });
}

function addWing(mesh, side) {
  addBlade(mesh, side, {
    stations: [
      [[1.3, 0.05, -0.6], [1.3, 0.05, -6.2], 0.56, [SKIN.accent, SKIN.accent, SKIN.camo]],
      [[6.2, 0.2, 3.1], [6.2, 0.2, 0.9], 0.24, [SKIN.accent]],
      [[7.5, 0.24, 4.1], [7.5, 0.24, 2.8], 0.16],
    ],
    profile: [
      [0, 0],
      [0.24, 1],
      [0.46, 0.86],
      [1, 0.4],
    ],
    part: PART.wing,
  });
  addBlade(mesh, side, {
    stations: [
      [[1.3, 0.05, 2.6], [1.3, 0.05, -1.4], 0.3, [SKIN.second]],
      [[2.7, 0.09, 0.5], [2.7, 0.09, -0.2], 0.2],
    ],
    part: PART.wing,
  });
}

function addTail(mesh, side) {
  addBlade(mesh, side, {
    stations: [
      [[1.36, 0.5, -3.2], [1.36, 0.5, -7.2], 0.36, [SKIN.dome, SKIN.camo]],
      [[1.44, 2.9, -5.5], [1.44, 2.9, -7.8], 0.26, [SKIN.accent]],
      [[1.48, 4, -6.6], [1.48, 4, -8], 0.2],
    ],
    lift: [1, 0, 0],
    part: PART.fin,
  });
}

function build() {
  const mesh = createMeshBuilder();
  addHull(mesh);

  for (const side of [-1, 1]) {
    addIntakeAndTailplane(mesh, side);
    addWing(mesh, side);
    addTail(mesh, side);
  }

  NOZZLES.forEach((nozzle) => addNozzle(mesh, nozzle));
  addRails(mesh, RAILS);

  return mesh.finish();
}

export const garuda = {
  build,
  rails: RAILS,
  plumes: NOZZLES.map(({ x, radius }) => ({ x, y: 0, place: -8.6, radius: radius * 0.62 })),
  tips: [
    [-7.5, 0.24, 2.9],
    [7.5, 0.24, 2.9],
  ],
  gun: [0.8, 0.2, 6.4],
  eye: [0, 1.15, 4.8],
};
