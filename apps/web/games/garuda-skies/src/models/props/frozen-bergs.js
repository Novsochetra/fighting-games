import { seededRandom } from '../../lib/random.js';
import { createMeshBuilder } from '../mesh-builder.js';
import { addGate } from './frozen-gate.js';
import { addBlock, addSpire } from './frozen-ice.js';

// Every berg is about one unit tall over the water; its size in metres comes with each copy.
function berg(seed, addParts) {
  const mesh = createMeshBuilder();
  addParts(mesh, seededRandom(seed));

  return mesh.finish();
}

export const buildTabular = () =>
  berg(7, (mesh, random) => {
    addBlock(mesh, random, { radius: 1.3, long: 1.75, tall: 0.86, sides: 26 });
    addBlock(mesh, random, { x: 1.05, far: 0.2, radius: 0.8, long: 1.25, tall: 1.02, sides: 15 });
    addBlock(mesh, random, { x: -2.85, far: 0.5, radius: 0.42, tall: 0.34, sides: 9 });
    addSpire(mesh, random, { x: -2.1, far: 1.05, radius: 0.3, tall: 0.36, lean: [-0.1, 0] });
  });

export const buildWedge = () =>
  berg(19, (mesh, random) => {
    addBlock(mesh, random, { radius: 1, long: 1.5, tall: 0.62, sides: 20, tilt: 0.34 });
    addSpire(mesh, random, { x: 1.2, far: -0.1, radius: 0.62, tall: 1.14, lean: [0.3, 0.1] });
    addBlock(mesh, random, { x: -1.7, far: 0.7, radius: 0.4, tall: 0.2, sides: 8 });
  });

export const buildPinnacle = () =>
  berg(23, (mesh, random) => {
    addSpire(mesh, random, { radius: 0.66, tall: 1.05, sides: 9, lean: [0.14, 0.05] });
    addSpire(mesh, random, { x: 0.62, far: 0.2, radius: 0.5, tall: 0.66, lean: [0.2, 0] });
    addSpire(mesh, random, { x: -0.52, far: -0.1, radius: 0.5, tall: 0.8, lean: [-0.24, 0.05] });
    addSpire(mesh, random, { x: -1.02, far: 0.2, radius: 0.4, tall: 0.42, lean: [-0.1, 0] });
    addBlock(mesh, random, { x: 0.05, far: 0.1, radius: 0.82, long: 1.45, tall: 0.22, sides: 14 });
  });

export const buildArch = () =>
  berg(41, (mesh, random) => {
    addGate(mesh, random, { hole: [0.58, 0.78], brow: [1.05, 1.08], deep: 0.34 });
    addSpire(mesh, random, {
      x: -1.05,
      radius: 0.55,
      tall: 1.2,
      sides: 8,
      lean: [-0.1, 0],
      thin: 0.8,
    });
    addBlock(mesh, random, { x: 1.25, far: 0.05, radius: 0.44, long: 1.35, tall: 0.5, sides: 13 });
    addBlock(mesh, random, { x: -1.85, far: 0.2, radius: 0.36, tall: 0.2, sides: 8 });
  });

export const buildGrowler = (seed) =>
  berg(seed, (mesh, random) => {
    addSpire(mesh, random, { radius: 1, tall: 0.8, sides: 5, lean: [0.3, 0.1], thin: 0.8 });
  });
