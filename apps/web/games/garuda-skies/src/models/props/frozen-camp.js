import { STUFF } from '../materials.js';
import { createMeshBuilder } from '../mesh-builder.js';
import { level, square } from '../shapes.js';

const moved = (ring, x, far) => ring.map(([left, y, deep]) => [left + x, y, deep + far]);

function addGable(mesh, { x = 0, far = 0, wide, deep, eaves, tall }) {
  const [frontRight, frontLeft, backLeft, backRight] = moved(square(eaves, wide, deep), x, far);
  const front = [x, eaves + tall, far + deep];
  const back = [x, eaves + tall, far - deep];
  const below = [x, eaves - 1, far];
  const snow = { skin: STUFF.snow, part: 0.08 };
  const boards = { skin: STUFF.wood, part: 0 };

  mesh.face([frontRight, front, back, backRight], below, snow);
  mesh.face([frontLeft, front, back, backLeft], below, snow);
  mesh.face([frontRight, frontLeft, front], below, boards);
  mesh.face([backRight, backLeft, back], below, boards);
}

function addWindow(mesh, x, y, far) {
  const pane = [
    [x - 0.5, y, far],
    [x + 0.5, y, far],
    [x + 0.5, y + 1.1, far],
    [x - 0.5, y + 1.1, far],
  ];
  mesh.face(pane, [x, y, far - Math.sign(far)], { skin: STUFF.gold, part: 0.3 });
}

function addHouse(mesh, { x = 0, far = 0, wide, deep, eaves }) {
  const foot = moved(square(-3, wide, deep), x, far);
  mesh.loft([foot, moved(square(eaves, wide, deep), x, far)], [STUFF.wood], 0);
  addGable(mesh, { x, far, wide: wide + 0.5, deep: deep + 0.5, eaves, tall: wide * 0.95 });
}

export function buildCabin() {
  const mesh = createMeshBuilder();
  addHouse(mesh, { wide: 2.8, deep: 4.2, eaves: 3.4 });
  mesh.loft(
    [moved(square(4, 0.45), 1.2, -1.8), moved(square(7.6, 0.45), 1.2, -1.8)],
    [STUFF.stoneDark],
    0,
  );

  for (const side of [-1, 1]) {
    addWindow(mesh, -1.2, 1.4, side * 4.24);
    addWindow(mesh, 1.2, 1.4, side * 4.24);
  }

  return mesh.finish();
}

const TOWER = [
  [-3, 3.4, STUFF.stone],
  [5, 3, STUFF.cloth],
  [10, 2.75, STUFF.stone],
  [15, 2.5, STUFF.cloth],
  [20, 2.3, STUFF.stoneDark],
  [20.4, 3.2, STUFF.stoneDark],
  [21, 3.2, STUFF.stoneDark],
  [21, 1.7, STUFF.gold],
  [24, 1.7, STUFF.cloth],
  [24.2, 2.3, STUFF.cloth],
  [27, 0.1, null],
];

// White and red so it shows against snow and rock alike, on a foot of bare stone.
export function buildLighthouse() {
  const mesh = createMeshBuilder();
  const rings = TOWER.map(([y, radius]) => level(y, radius, 8));
  mesh.loft(
    rings,
    TOWER.slice(0, -1).map(([, , skin]) => skin),
    0.04,
  );
  mesh.loft(
    [level(-9, 9, 9), level(-1, 7.4, 9), level(0.4, 5, 9)],
    [STUFF.rockDark, STUFF.snow],
    0,
  );
  mesh.face(level(0.4, 5, 9), [0, -4, 0], { skin: STUFF.snow, part: 0.08 });
  addHouse(mesh, { x: 7.5, far: 1, wide: 2.4, deep: 3.4, eaves: 3 });

  return mesh.finish();
}
