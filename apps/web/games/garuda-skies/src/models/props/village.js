import { STUFF } from '../materials.js';
import { createMeshBuilder } from '../mesh-builder.js';
import { level, square } from '../shapes.js';

const at = (ring, x, deep) => ring.map(([left, y, far]) => [left + x, y, far + deep]);

function addRoof(mesh, { y, wide, deep, tall }) {
  const [frontRight, frontLeft, backLeft, backRight] = square(y, wide, deep);
  const front = [0, y + tall, deep * 0.72];
  const back = [0, y + tall, -deep * 0.72];
  const below = [0, y - 1, 0];
  const look = { skin: STUFF.roof, part: 0.05 };

  mesh.face([frontRight, front, back, backRight], below, look);
  mesh.face([frontLeft, front, back, backLeft], below, look);
  mesh.face([frontRight, frontLeft, front], below, look);
  mesh.face([backRight, backLeft, back], below, look);
}

export function buildHut() {
  const mesh = createMeshBuilder();

  for (const [x, deep] of [
    [2.6, 3.4],
    [-2.6, 3.4],
    [2.6, -3.4],
    [-2.6, -3.4],
  ]) {
    mesh.loft([at(level(-4, 0.24, 4), x, deep), at(level(3, 0.24, 4), x, deep)], [STUFF.trunk], 0);
  }

  mesh.loft([square(3, 3.4, 4.6), square(3.4, 3.4, 4.6)], [STUFF.wood], 0);
  mesh.face(square(3.4, 3.4, 4.6), [0, 0, 0], { skin: STUFF.wood, part: 0.05 });
  mesh.loft([square(3.4, 2.6, 3.6), square(6, 2.6, 3.6)], [STUFF.wood], 0);
  addRoof(mesh, { y: 5.8, wide: 3.7, deep: 4.8, tall: 3.4 });

  return mesh.finish();
}

export function buildBoat() {
  const mesh = createMeshBuilder();
  const slice = (place, wide, top) => [
    [wide, top, place],
    [-wide, top, place],
    [-wide * 0.5, -0.5, place],
    [wide * 0.5, -0.5, place],
  ];
  const rings = [
    slice(9, 0.1, 2.6),
    slice(6, 1.3, 1.4),
    slice(0, 2, 1),
    slice(-6, 1.4, 1.3),
    slice(-8.4, 0.3, 2.2),
  ];

  mesh.loft(rings, Array(4).fill(STUFF.wood), 0);
  mesh.loft([level(1, 0.2, 4), level(15, 0.14, 4)], [STUFF.trunk], 0);
  mesh.face(
    [
      [0, 14.6, 0.2],
      [0, 3, 6.4],
      [0.7, 2.6, 0.3],
    ],
    [-9, 6, 0],
    { skin: STUFF.cloth, part: 0.16 },
  );
  mesh.face(
    [
      [0, 14.6, -0.2],
      [0.9, 2.8, -0.3],
      [0, 2.8, -6.8],
    ],
    [-9, 6, 0],
    { skin: STUFF.cloth, part: 0.16 },
  );

  return mesh.finish();
}
