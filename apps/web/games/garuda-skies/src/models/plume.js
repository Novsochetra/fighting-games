import { SKIN } from './materials.js';
import { createMeshBuilder } from './mesh-builder.js';
import { round } from './shapes.js';

const PROFILE = [
  [0, 0.82],
  [-0.14, 1],
  [-0.42, 0.78],
  [-0.74, 0.42],
  [-1, 0.03],
];

// One unit long and one wide, stretched to size when drawn; layer 2 is the white core.
export function buildPlume(layer) {
  const mesh = createMeshBuilder();
  const rings = PROFILE.map(([place, radius]) => round({ z: place, radius }));
  mesh.loft(rings, Array(4).fill(SKIN.plume + layer), 0);

  return mesh.finish();
}
