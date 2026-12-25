import { FINISH } from './clay.js';
import { dot, minus } from './vectors.js';

const DARKEST = 0.42;

function covered(at, out, block) {
  const toward = minus(block.at, at);
  const far = Math.sqrt(dot(toward, toward));

  if (far < block.size * 1.25) {
    return 0;
  }

  return (Math.max(0, dot(out, toward) / far) * block.size ** 2) / far ** 2;
}

export const openness = (at, out, blocks) =>
  Math.max(DARKEST, 1 - 1.5 * blocks.reduce((sum, block) => sum + covered(at, out, block), 0));

// the blocks are round stand-ins for the parts, as rays against the mesh would slow the load
export function shadeFolds({ pos, nor, col, ext }, blocks) {
  for (let i = 0; i < pos.length; i += 3) {
    if (ext[(i / 3) * 4 + 3] < FINISH.glass) {
      const open = openness(
        [pos[i], pos[i + 1], pos[i + 2]],
        [nor[i], nor[i + 1], nor[i + 2]],
        blocks,
      );
      col[i] *= open;
      col[i + 1] *= open;
      col[i + 2] *= open;
    }
  }
}
