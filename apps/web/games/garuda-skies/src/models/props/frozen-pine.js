import { STUFF } from '../materials.js';
import { createMeshBuilder } from '../mesh-builder.js';
import { level } from '../shapes.js';

// foot, top and reach of each skirt of branches, for a tree one unit tall.
const SKIRTS = [
  [0.1, 0.52, 0.25],
  [0.34, 0.78, 0.19],
  [0.58, 1, 0.12],
];

export function buildPine(sides, snowed) {
  const mesh = createMeshBuilder();
  mesh.loft([level(-0.04, 0.03, 4), level(0.2, 0.025, 4)], [STUFF.trunk], 0);

  SKIRTS.forEach(([foot, top, reach], i) => {
    const share = snowed + i * 0.1;
    const middle = foot + (top - foot) * (1 - share);
    const rim = level(foot, reach, sides, i * 0.5);
    const waist = level(middle, reach * share, sides, i * 0.5);
    const inside = [0, foot, 0];

    mesh.loft([rim, waist], [STUFF.leaf], 0.02);
    waist.forEach((corner, j) => {
      const next = waist[(j + 1) % sides];
      mesh.face([corner, next, [0, top, 0]], inside, { skin: STUFF.leafLight, part: 0 });
    });
  });

  return mesh.finish();
}
