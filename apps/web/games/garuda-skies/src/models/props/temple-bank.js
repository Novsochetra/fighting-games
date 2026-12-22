import { STUFF } from '../materials.js';
import { createMeshBuilder } from '../mesh-builder.js';
import { extrude, frameAt } from './temple-kit.js';

const { stone, stoneDark, gold } = STUFF;

// Metres of one length of a moat's bank, laid along x with the water on the side of +z.
export const BANK_LONG = 42;

export function buildBank() {
  const mesh = createMeshBuilder();
  const line = [
    [-3.4, -0.6, gold],
    [-3.4, 0.5, gold],
    [0.4, 0.5, stone],
    [0.4, -2.2, gold],
    [3.2, -2.2, stone],
    [3.2, -4.8, gold],
    [5.8, -4.8, stoneDark],
    [5.8, -9.4, stoneDark],
  ];
  const long = { from: -BANK_LONG / 2, upto: BANK_LONG / 2 };
  extrude(mesh, frameAt({ east: true }), { ...long, line, core: [-6, -12] });

  return mesh.finish();
}
