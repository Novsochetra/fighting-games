import { TAU } from '../../lib/scalar.js';
import { STUFF } from '../materials.js';
import { createMeshBuilder } from '../mesh-builder.js';
import { level } from '../shapes.js';

const TALL = 20;
const LAYERS = [
  { count: 5, lift: -0.6, turn: 0.3, long: 4.7 },
  { count: 7, lift: -0.04, turn: 0, long: 5.6 },
  { count: 6, lift: 0.56, turn: 0.5, long: 5.3 },
];

function addFan(mesh, turn, { lift, long }) {
  const flat = Math.sqrt(1 - lift * lift);
  const at = (reach, aside, rise = 0) => [
    Math.cos(turn) * flat * reach - Math.sin(turn) * aside,
    TALL + lift * reach + rise,
    Math.sin(turn) * flat * reach + Math.cos(turn) * aside,
  ];
  const stem = at(0.6, 0);
  const tip = at(long, 0, -0.2);
  const below = [0, TALL - 60, 0];

  for (const side of [-1, 1]) {
    const edge = [at(long * 0.62, side * 2.1, -0.7), at(long * 0.94, side * 1.3, -0.5)];
    const skin = lift > 0 === side > 0 ? STUFF.leafLight : STUFF.leaf;
    mesh.face([stem, ...edge, tip], below, { skin, part: lift * 0.12 });
  }
}

function addHeart(mesh) {
  const rings = [
    level(TALL - 2.6, 0.8, 5),
    level(TALL - 0.4, 2.8, 5, 0.4),
    level(TALL + 2, 2.4, 5),
    level(TALL + 4.4, 0.5, 5),
  ];
  mesh.loft(rings, [STUFF.leaf, STUFF.leaf, STUFF.leafLight], 0);
}

export function buildSugarPalm() {
  const mesh = createMeshBuilder();
  mesh.loft([level(-1, 0.62, 4), level(TALL, 0.42, 4)], [STUFF.trunk], 0);
  addHeart(mesh);

  for (const layer of LAYERS) {
    for (let i = 0; i < layer.count; i++) {
      addFan(mesh, ((i + layer.turn) / layer.count) * TAU, layer);
    }
  }

  return mesh.finish();
}
