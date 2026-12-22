import { PART, SKIN } from '../materials.js';
import { createMeshBuilder } from '../mesh-builder.js';
import { addBlade, addBody, addCanopy, addDuct, addNozzle, addRails, capBody } from './parts.js';

const RAILS = [
  [-3.9, -0.6, -2.7],
  [3.9, -0.6, -2.7],
  [-2.5, -0.65, -1.2],
  [2.5, -0.65, -1.2],
];

function addHull(mesh) {
  const slices = [
    [11.2, 0.02, 0.02, -0.02, SKIN.dome],
    [9.2, 0.27, 0.24, -0.28, SKIN.dome],
    [7.4, 0.52, 0.44, -0.5],
    [4.8, 0.84, 0.8, -0.74],
    [1.4, 1.1, 1.1, -0.95],
    [-2, 1.26, 1.2, -1.05, SKIN.second],
    [-6.2, 1.22, 1.14, -1.08],
  ];
  addBody(mesh, slices);
  capBody(mesh, slices[slices.length - 1], SKIN.metal);

  addBody(mesh, [
    [2.4, 0.4, 1.5, 0.6, SKIN.second],
    [-1.4, 0.44, 1.72, 0.6, SKIN.second],
    [-6.6, 0.26, 1.5, 0.6],
  ]);
  addCanopy(mesh, [
    [7, 0.1, 0.52, 0.3],
    [5.9, 0.42, 1.12, 0.3],
    [4.6, 0.52, 1.52, 0.3],
    [3.2, 0.48, 1.6, 0.3],
    [2.2, 0.36, 1.46, 0.3],
  ]);
}

function addSurfaces(mesh, side) {
  addDuct(
    mesh,
    side,
    [
      [3.2, 0.6, 1.62, 0.66, -0.66, SKIN.second],
      [1.9, 0.6, 1.78, 0.74, -0.74],
      [-2, 0.6, 1.74, 0.74, -0.78, SKIN.second],
      [-5.4, 0.6, 1.2, 0.6, -0.6],
    ],
    0.9,
  );
  addBlade(mesh, side, {
    stations: [
      [[1.1, 0, 4.2], [1.1, 0, -6], 0.6, [SKIN.accent, SKIN.camo, SKIN.second]],
      [[6, -0.12, -3.6], [6, -0.12, -5.85], 0.2, [SKIN.accent]],
      [[7.1, -0.15, -5.2], [7.1, -0.15, -5.8], 0.14],
    ],
    profile: [
      [0, 0],
      [0.2, 1],
      [0.84, 0.6],
      [1, 0.4],
    ],
    part: PART.wing,
  });
}

function addTail(mesh) {
  addBlade(mesh, 1, {
    stations: [
      [[0, 1.2, -1], [0, 1.2, -7], 0.6, [SKIN.accent, SKIN.second]],
      [[0, 3, -3.4], [0, 3, -7.5], 0.48, [SKIN.camo]],
      [[0, 4.7, -5.66], [0, 4.7, -8.04], 0.36, [SKIN.accent]],
      [[0, 5.5, -6.7], [0, 5.5, -8.3], 0.28],
    ],
    lift: [1, 0, 0],
    part: PART.fin,
  });
}

function build() {
  const mesh = createMeshBuilder();
  addHull(mesh);
  addSurfaces(mesh, -1);
  addSurfaces(mesh, 1);
  addTail(mesh);
  addNozzle(mesh, { place: -6.1, radius: 1.12, long: 2.5, sides: 12, lip: SKIN.dark });
  addRails(mesh, RAILS);

  return mesh.finish();
}

export const naga = {
  build,
  rails: RAILS,
  plumes: [{ x: 0, y: 0, place: -8.4, radius: 0.72 }],
  tips: [
    [-7, -0.16, -5.5],
    [7, -0.16, -5.5],
  ],
  gun: [0.9, 0.2, 6],
  eye: [0, 1.25, 4.6],
};
