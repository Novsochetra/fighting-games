import { DEGREE, TAU } from '../../lib/scalar.js';
import { STUFF } from '../materials.js';
import { createMeshBuilder } from '../mesh-builder.js';
import { level } from '../shapes.js';

const shifted = (ring, x) => ring.map(([left, y, deep]) => [left + x, y, deep]);

function addTrunk(mesh, tall, lean) {
  const rings = [0, 0.4, 0.75, 1].map((share) =>
    shifted(level(tall * share, 0.5 - share * 0.22, 5), lean * share * share),
  );
  mesh.loft(rings, [STUFF.trunk, STUFF.trunk, STUFF.trunk], 0);
}

function addFrond(mesh, { crown, turn, long, droop }) {
  const out = (reach, y, aside) => [
    crown[0] + Math.cos(turn) * reach - Math.sin(turn) * aside,
    crown[1] + y,
    crown[2] + Math.sin(turn) * reach + Math.cos(turn) * aside,
  ];
  const below = [crown[0], crown[1] - 40, crown[2]];
  const spine = [out(0, 0, 0), out(long * 0.5, 1.1, 0), out(long, -droop, 0)];

  for (const side of [-1, 1]) {
    const edge = out(long * 0.52, 0.2, side * long * 0.2);
    const look = { skin: side > 0 ? STUFF.leafLight : STUFF.leaf, part: 0.12 };
    mesh.face([spine[0], spine[1], edge], below, look);
    mesh.face([spine[1], spine[2], edge], below, look);
  }
}

export function buildPalm({ tall, lean, fronds, long, droop }) {
  const mesh = createMeshBuilder();
  addTrunk(mesh, tall, lean);

  for (let i = 0; i < fronds; i++) {
    const turn = (i / fronds) * TAU + (i % 2) * 9 * DEGREE;
    addFrond(mesh, { crown: [lean, tall, 0], turn, long, droop: droop + (i % 3) * 0.9 });
  }

  return mesh.finish();
}
