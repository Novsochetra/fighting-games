import { PART, SKIN } from '../materials.js';
import { createMeshBuilder } from '../mesh-builder.js';
import { mirrored } from '../shapes.js';
import { addBlade, addBody, addCanopy } from './parts.js';

const HULL = { skin: SKIN.camo, part: PART.hull };
const EXHAUST = { x: 2.05, y: 0.8, place: -2.5 };

function addWingHalf(mesh, side) {
  const inner = [SKIN.accent, SKIN.camo, SKIN.camo, SKIN.accent];
  const outer = [SKIN.accent, SKIN.second, SKIN.second, SKIN.accent];

  addBlade(mesh, side, {
    stations: [
      [[0, 0, 8], [0, 0.05, -3.2], 1.9, inner],
      [[1.5, 0, 5.3], [1.5, 0.03, -4.66], 1.6, inner],
      [[3.9, 0, 2.81], [3.9, 0, -7], 0.9, inner],
      [[6.8, -0.24, -0.2], [6.8, -0.24, -5.1], 0.5, outer],
      [[9.4, -0.46, -2.9], [9.4, -0.46, -3.4], 0.14],
    ],
    profile: [
      [0, 0],
      [0.09, 0.34],
      [0.45, 1],
      [0.94, 0.2],
      [1, 0.1],
    ],
    part: PART.wing,
  });
}

// [place, half width, half width of the flat top, top, low]
const humpAt = ([place, wide, flat, top, low], lean = 0) => [
  [EXHAUST.x - wide, low, place],
  [EXHAUST.x - flat, top, place - lean],
  [EXHAUST.x + flat, top, place - lean],
  [EXHAUST.x + wide, low, place],
];

function addEngine(mesh, side) {
  const rings = [
    humpAt([2.7, 0.95, 0.6, 0.98, 0.3], 0.9),
    humpAt([-0.2, 1.18, 0.74, 1.32, 0.3]),
    humpAt([EXHAUST.place, 1.1, 0.86, 1.24, 0.3]),
  ].map((ring) => mirrored(ring, side));
  mesh.loft(rings, [SKIN.dome, SKIN.dome], PART.hull);
  mesh.face(rings[0], rings[1][0], { ...HULL, skin: SKIN.dark });
  mesh.face(rings[2], rings[1][0], { ...HULL, skin: SKIN.metal });

  const slot = humpAt([EXHAUST.place - 0.06, 0.94, 0.78, 1.12, 0.44]);
  mesh.face(mirrored(slot, side), rings[1][0], { ...HULL, skin: SKIN.glow });
}

function addTrough(mesh, side) {
  const { x, place } = EXHAUST;
  const deck = [
    [x - 0.95, 0.46, place],
    [x + 0.95, 0.38, place],
    [x + 0.95, 0.2, -5.7],
    [x - 0.95, 0.22, -4.1],
  ];
  mesh.plate({
    outline: mirrored(deck, side),
    thickness: [0.1, 0.1, 0.1, 0.1],
    lift: [0, 1, 0],
    ...HULL,
    skin: SKIN.dark,
  });

  for (const [across, end] of [
    [x - 1, -4.3],
    [x + 1, -5.9],
  ]) {
    const wall = [
      [across, 0.2, place],
      [across, 1.04, place],
      [across, 0.16, end],
    ];
    mesh.plate({
      outline: mirrored(wall, side),
      thickness: [0.24, 0.16, 0.16],
      lift: [1, 0, 0],
      ...HULL,
    });
  }
}

function build() {
  const mesh = createMeshBuilder();
  addCanopy(mesh, [
    [5.4, 0.1, 0.5, 0.2],
    [4.2, 0.6, 1.16, 0.2],
    [2.9, 0.76, 1.6, 0.2],
    [1.3, 0.62, 1.5, 0.2],
  ]);
  addBody(mesh, [
    [1.3, 0.62, 1.5, 0.2, SKIN.dome],
    [-0.8, 0.5, 1.36, 0.2, SKIN.dome],
    [-3.2, 0.12, 0.4, 0.1],
  ]);

  for (const side of [-1, 1]) {
    addWingHalf(mesh, side);
    addEngine(mesh, side);
    addTrough(mesh, side);
  }

  return mesh.finish();
}

export const rahu = {
  build,
  isStealthy: true,
  rails: [
    [-2.2, -0.95, 0.4],
    [2.2, -0.95, 0.4],
    [-1, -1.15, 1.2],
    [1, -1.15, 1.2],
  ],
  plumes: [-1, 1].map((side) => ({
    x: side * EXHAUST.x,
    y: EXHAUST.y,
    place: EXHAUST.place - 0.1,
    radius: 0.5,
  })),
  tips: [
    [-9.4, -0.46, -3.2],
    [9.4, -0.46, -3.2],
  ],
  gun: [1.2, 0.2, 5],
  eye: [0, 1.3, 3],
};
