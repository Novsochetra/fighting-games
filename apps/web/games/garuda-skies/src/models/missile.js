import { DEGREE } from '../lib/scalar.js';
import { add, scale } from '../lib/vectors.js';
import { PART, SKIN } from './materials.js';
import { createMeshBuilder } from './mesh-builder.js';
import { round } from './shapes.js';

function addMissileFin(mesh, angle) {
  const out = [Math.cos(angle * DEGREE), Math.sin(angle * DEGREE), 0];
  const corner = (reach, place) => add(scale(out, reach), [0, 0, place]);

  mesh.plate({
    outline: [corner(0.12, -0.9), corner(0.52, -1.35), corner(0.52, -1.65), corner(0.12, -1.6)],
    thickness: [0.05, 0.05, 0.05, 0.05],
    lift: [-out[1], out[0], 0],
    skin: SKIN.second,
    part: PART.missile,
  });
}

export function buildMissile() {
  const mesh = createMeshBuilder();
  const slices = [
    [1.75, 0.02],
    [1.3, 0.15],
    [0.9, 0.17],
    [-1.6, 0.17],
  ];
  const rings = slices.map(([place, radius]) => round({ z: place, radius, sides: 6 }));

  mesh.loft(rings, [SKIN.accent, SKIN.accent, SKIN.white], PART.missile);
  mesh.face(rings[3], [0, 0, 0], { skin: SKIN.dark, part: PART.missile });
  [45, 135, 225, 315].forEach((angle) => addMissileFin(mesh, angle));

  return mesh.finish();
}
