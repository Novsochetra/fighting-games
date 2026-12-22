import { PART, SKIN } from '../materials.js';
import { createMeshBuilder } from '../mesh-builder.js';
import { addBody, addCanopy, addFin, addNozzle, addRails, addWing, capBody } from './parts.js';

const RAILS = [
  [-5.1, -0.42, -2.4],
  [5.1, -0.42, -2.4],
  [-3.5, -0.5, -0.8],
  [3.5, -0.5, -0.8],
];
const NOZZLES = [
  { x: -0.95, place: -6, radius: 0.76 },
  { x: 0.95, place: -6, radius: 0.76 },
];

function addHull(mesh) {
  addBody(mesh, [
    [10.4, 0.02, 0.02, -0.02, SKIN.dome],
    [9, 0.34, 0.26, -0.3, SKIN.dome],
    [7.5, 0.6, 0.46, -0.5],
    [5.2, 0.86, 0.72, -0.7],
    [1.8, 1, 0.95, -0.8],
  ]);

  const trunk = [
    [2.6, 1.85, 0.62, -0.88],
    [0, 2.05, 0.84, -0.9],
    [-3.6, 2, 0.78, -0.76],
    [-6.4, 1.8, 0.62, -0.58],
  ];
  addBody(mesh, trunk);
  capBody(mesh, trunk[0], SKIN.dark);
  capBody(mesh, trunk[3], SKIN.metal);

  addBody(mesh, [
    [1.9, 0.5, 1.3, 0.5],
    [-1.2, 0.5, 1.16, 0.4],
    [-5.6, 0.22, 0.72, 0.3],
  ]);
  addCanopy(mesh, [
    [6.5, 0.1, 0.6, 0.4],
    [5.4, 0.46, 1.2, 0.4],
    [3.9, 0.58, 1.62, 0.4],
    [2.6, 0.54, 1.5, 0.4],
    [1.4, 0.3, 1.18, 0.4],
  ]);
}

function addSurfaces(mesh, side) {
  addWing(mesh, side, {
    outline: [
      [1.7, 0.12, 2.3],
      [6.5, 0.02, -2.9],
      [6.5, 0.02, -4.5],
      [1.7, 0.12, -4.9],
    ],
    thickness: [0.42, 0.16, 0.14, 0.3],
  });
  addWing(mesh, side, {
    outline: [
      [0.7, 0.16, 5.6],
      [1.9, 0.14, 2.2],
      [1.7, 0.14, 0],
      [0.7, 0.16, 0],
    ],
    thickness: [0.08, 0.2, 0.3, 0.3],
    part: PART.hull,
  });
  addWing(mesh, side, {
    outline: [
      [1.5, -0.04, -5.2],
      [4.5, -0.1, -7.5],
      [4.5, -0.1, -8.7],
      [1.5, -0.04, -8],
    ],
    thickness: [0.26, 0.14, 0.12, 0.2],
    part: PART.tail,
  });
}

function addTail(mesh, side) {
  const slope = { foot: [1.55, 0.55], lean: 0.36 };

  addFin(mesh, side, {
    ...slope,
    corners: [
      [0, -2.9],
      [2.75, -5.45],
      [2.75, -7.35],
      [0, -6.9],
    ],
    thickness: [0.3, 0.2, 0.18, 0.26],
  });
  addFin(mesh, side, {
    ...slope,
    corners: [
      [2.75, -5.45],
      [3.55, -6.2],
      [3.55, -7.5],
      [2.75, -7.35],
    ],
    thickness: [0.22, 0.18, 0.16, 0.2],
    skin: SKIN.accent,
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

export const hanuman = {
  build,
  rails: RAILS,
  plumes: NOZZLES.map(({ x, radius }) => ({ x, y: 0, place: -8.4, radius: radius * 0.62 })),
  tips: [
    [-6.5, 0.02, -4.2],
    [6.5, 0.02, -4.2],
  ],
  gun: [1.1, 0.3, 5.4],
  eye: [0, 1.35, 4.1],
};
