import { seededRandom } from '../../lib/random.js';
import { STUFF } from '../materials.js';
import { createMeshBuilder } from '../mesh-builder.js';
import { addGate } from './frozen-gate.js';
import { addSpire, spread } from './frozen-ice.js';

const HOLLOW = [
  { share: 0.9, deep: 0.2, skin: STUFF.iceDeep },
  { share: 0.84, deep: 0.08, skin: STUFF.iceDeep },
  { share: 0.7, deep: -0.05, skin: STUFF.bloom },
  { share: 0.5, deep: -0.16, skin: STUFF.bloom },
];

// The hollow is seen from within: its faces look at the middle of the cave, and get darker inward.
function addHollow(mesh, random, mouth) {
  let near = mouth;

  for (const { share, deep, skin } of HOLLOW) {
    const far = mouth.map(([x, y]) => [
      x * share + spread(random, 0.02),
      y * share + spread(random, 0.02),
      deep + spread(random, 0.03),
    ]);

    for (let i = 0; i + 1 < near.length; i++) {
      const outside = [near[i][0] * 5, near[i][1] * 5 + 0.4, near[i][2]];
      const look = { skin, part: 0.12 + deep * 0.5 + spread(random, 0.12) };
      mesh.face([near[i], near[i + 1], far[i + 1], far[i]], outside, look);
    }

    near = far;
  }

  mesh.face(near, [0, 0.3, -9], { skin: STUFF.bloom, part: -0.5 });
}

function addIcicles(mesh, random, mouth) {
  for (let i = 2; i + 2 < mouth.length; i++) {
    const [x, y, deep] = mouth[i];
    const wide = 0.02 + random() * 0.02;
    const tip = [x, y - 0.06 - random() * 0.17, deep];
    const look = { skin: STUFF.ice, part: 0.2 };
    mesh.face([[x - wide, y + 0.02, deep], [x + wide, y + 0.02, deep], tip], [x, y, -9], look);
  }
}

// A cave mouth one unit tall. It stands out from the glacier's wall, as nothing can be cut into it.
export function buildCave() {
  const mesh = createMeshBuilder();
  const random = seededRandom(67);
  const mouth = addGate(mesh, random, { hole: [0.52, 0.84], brow: [1.02, 1.12], deep: 0.44 });

  addHollow(mesh, random, mouth);
  addIcicles(mesh, random, mouth);
  addSpire(mesh, random, { x: -1.2, far: 0, radius: 0.4, tall: 0.9, sides: 7, thin: 0.9 });
  addSpire(mesh, random, { x: 1.25, far: -0.05, radius: 0.42, tall: 0.8, sides: 7, thin: 0.9 });
  addSpire(mesh, random, { x: 0.95, far: 0.55, radius: 0.2, tall: 0.24, sides: 5 });

  return mesh.finish();
}
