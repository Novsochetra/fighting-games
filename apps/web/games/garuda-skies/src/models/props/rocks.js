import { seededRandom } from '../../lib/random.js';
import { STUFF } from '../materials.js';
import { createMeshBuilder } from '../mesh-builder.js';
import { level } from '../shapes.js';

const jagged = (ring, random, rough) =>
  ring.map(([x, y, deep]) => {
    const swell = 1 + (random() - 0.5) * rough;

    return [x * swell, y + (random() - 0.5) * rough * 0.25, deep * swell];
  });

// profile: [height, radius] from foot to top, all for a rock one unit tall.
export function buildRock({ seed, profile, sides = 7, rough = 0.4, skins, cap }) {
  const mesh = createMeshBuilder();
  const random = seededRandom(seed);
  const rings = profile.map(([y, radius]) => jagged(level(y, radius, sides), random, rough));

  mesh.loft(rings, skins, 0);
  mesh.face(rings[rings.length - 1], [0, -1, 0], { skin: cap, part: 0.06 });

  return mesh.finish();
}

export const buildBoulder = (seed, pale) =>
  buildRock({
    seed,
    profile: [
      [-0.3, 0.86],
      [0.3, 1],
      [0.74, 0.8],
      [1, 0.36],
    ],
    skins: pale
      ? [STUFF.rock, STUFF.rock, STUFF.rock]
      : [STUFF.rockDark, STUFF.rockDark, STUFF.rock],
    cap: pale ? STUFF.rock : STUFF.rockDark,
  });
