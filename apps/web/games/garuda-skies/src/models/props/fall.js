import { STUFF } from '../materials.js';
import { createMeshBuilder } from '../mesh-builder.js';

const BEHIND = [0, 0.5, -10];

export function buildFall() {
  const mesh = createMeshBuilder();
  const curve = [
    [1.02, -0.1, 0.09],
    [1, 0.02, 0.1],
    [0.86, 0.07, 0.1],
    [0.4, 0.1, 0.12],
    [-0.02, 0.12, 0.16],
  ];
  const look = { skin: STUFF.fall, part: 0 };

  for (let i = 0; i + 1 < curve.length; i++) {
    const [high, out, wide] = curve[i];
    const [low, farther, wider] = curve[i + 1];
    const middleHigh = [0, high, out + 0.02];
    const middleLow = [0, low, farther + 0.02];
    mesh.face([[-wide, high, out], middleHigh, middleLow, [-wider, low, farther]], BEHIND, look);
    mesh.face([middleHigh, [wide, high, out], [wider, low, farther], middleLow], BEHIND, look);
  }

  return mesh.finish();
}
