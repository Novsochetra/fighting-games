import { seededRandom } from '../../lib/random.js';
import { TAU } from '../../lib/scalar.js';
import { STUFF } from '../materials.js';
import { createMeshBuilder } from '../mesh-builder.js';
import { level, square } from '../shapes.js';
import { moved, redented, sidesOf } from './temple-kit.js';

const { stone, stoneDark, gold, rockDark, leaf, leafLight, trunk } = STUFF;

function addRubble(mesh, random) {
  for (let i = 0; i < 16; i++) {
    const angle = random() * TAU;
    const gap = 0.3 + random() * 0.34;
    const wide = 0.02 + random() * 0.035;
    const ring = (y) =>
      moved(square(y, wide, wide * 0.7), Math.cos(angle) * gap, Math.sin(angle) * gap);
    mesh.loft([ring(-0.06), ring(wide)], [stoneDark], 0);
    mesh.face(ring(wide), [0, -9, 0], { skin: random() < 0.4 ? leaf : stone, part: 0 });
  }
}

export function buildRuin() {
  const mesh = createMeshBuilder();
  const random = seededRandom(83);
  const broken = redented(0.92, 0.13).map(([x, y, deep]) => [x, y - random() * 0.22, deep]);
  const rings = [
    redented(-0.05, 0.27),
    redented(0.05, 0.27),
    redented(0.08, 0.22),
    redented(0.42, 0.21),
    redented(0.47, 0.26),
    redented(0.52, 0.2),
    redented(0.62, 0.2),
    redented(0.66, 0.23),
    redented(0.7, 0.17),
    broken,
  ];
  const skins = [stoneDark, stone, stone, gold, leaf, stoneDark, gold, stone, stoneDark];
  mesh.loft(rings, skins, 0);
  mesh.face(broken, [0, -9, 0], { skin: leafLight, part: 0 });
  mesh.loft([square(-0.1, 0.44), square(0.025, 0.42)], [stoneDark], 0);
  mesh.face(square(0.025, 0.42), [0, -9, 0], { skin: stone, part: -0.05 });

  for (const side of sidesOf(0.22, 0.22)) {
    const door = [
      [-0.07, 0.04],
      [0.07, 0.04],
      [0.07, 0.3],
      [-0.07, 0.3],
    ].map(([place, y]) => side.spot(place, 0.012, y));
    mesh.face(door, [0, 0.2, 0], { skin: rockDark, part: 0 });
  }

  addRubble(mesh, random);

  return mesh.finish();
}

function addBlob(mesh, { x, y, deep, radius }) {
  const ring = (high, wide, turn) =>
    moved(level(y + high * radius, wide * radius, 7, turn), x, deep);
  const rings = [ring(-0.42, 0.5, 0), ring(0, 1, 0.2), ring(0.42, 0.78, 0), ring(0.72, 0.28, 0)];
  mesh.loft(rings, [leaf, leaf, leafLight], 0);
  mesh.face(rings[3], [x, y - 90, deep], { skin: leafLight, part: 0.08 });
}

export function buildFig() {
  const mesh = createMeshBuilder();
  mesh.loft(
    [level(4, 3.4, 7), level(12, 2, 7), level(30, 1.5, 7), level(38, 1.2, 7)],
    [trunk, trunk, trunk],
    0.08,
  );

  for (let i = 0; i < 8; i++) {
    const turn = (i / 8) * TAU + (i % 3) * 0.2;
    const long = 9 + (i % 3) * 5;
    const at = (gap, y, aside) => [Math.cos(turn + aside) * gap, y, Math.sin(turn + aside) * gap];
    const root = [
      at(1.6, 13, 0),
      at(long * 0.5, 3.4, -0.16),
      at(long, -1, 0),
      at(long * 0.5, 2, 0.2),
    ];
    mesh.face(root, [0, -30, 0], { skin: trunk, part: 0.12 });
  }

  for (const [x, y, deep, radius] of [
    [0, 44, 0, 11],
    [9, 38, 4, 8],
    [-8, 39, 6, 8.5],
    [-3, 37, -9, 8],
    [7, 41, -7, 7],
  ]) {
    addBlob(mesh, { x, y, deep, radius });
  }

  return mesh.finish();
}
