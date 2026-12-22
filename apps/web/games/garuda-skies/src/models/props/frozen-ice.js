import { TAU } from '../../lib/scalar.js';
import { cross, dot, normalize, subtract } from '../../lib/vectors.js';
import { STUFF } from '../materials.js';

export const spread = (random, reach) => (random() - 0.5) * 2 * reach;

const middleOf = (corners) =>
  [0, 1, 2].map((axis) => corners.reduce((sum, corner) => sum + corner[axis], 0) / corners.length);

function skinOf([first, second, third], center, bare) {
  const normal = normalize(cross(subtract(second, first), subtract(third, first)));
  const up = dot(normal, subtract(first, center)) < 0 ? -normal[1] : normal[1];

  return up > 0.55 ? STUFF.snow : bare;
}

// Two triangles, each with its own light, so ice breaks into clear facets.
export function shard(mesh, random, corners, { center, skin, rough = 0.3 }) {
  const [first, second, third, fourth] = corners;
  const own = skin === STUFF.ice && random() < 0.13 ? STUFF.iceDeep : skin;

  for (const piece of [
    [first, second, third],
    [first, third, fourth],
  ]) {
    const found = skinOf(piece, center, own);
    mesh.face(piece, center, { skin: found, part: found === own ? spread(random, rough) : 0.08 });
  }
}

export function shardBand(mesh, random, [low, high], skinAt) {
  const center = middleOf([...low, ...high]);

  low.forEach((corner, i) => {
    const next = (i + 1) % low.length;
    shard(mesh, random, [corner, low[next], high[next], high[i]], { center, skin: skinAt(i) });
  });
}

const WALL = [
  [-0.14, 1.04, STUFF.iceDeep],
  [0.05, 0.95, STUFF.iceDeep],
  [0.13, 1.03, STUFF.ice],
  [0.42, 0.99, STUFF.iceDeep],
  [0.47, 0.985, STUFF.ice],
  [0.8, 0.96, STUFF.ice],
  [1, 0.9, STUFF.snow],
  [1.03, 0.74, STUFF.snow],
];

export function addBlock(mesh, random, block) {
  const { x = 0, far = 0, radius, long = 1, tall, sides = 13, tilt = 0 } = block;
  const swells = Array.from({ length: sides }, (_, i) => (i % 3 ? 1 : 0.86) + spread(random, 0.09));
  const lifts = Array.from({ length: sides }, () => spread(random, 0.04));

  const rings = WALL.map(([share, wide]) =>
    swells.map((swell, i) => {
      const angle = (i / sides) * TAU;
      const reach = radius * wide * (swell + spread(random, 0.025));
      const aside = Math.cos(angle) * reach * long;
      const high = share < 0.2 ? share * Math.min(1, tall * 1.4) : share * tall;

      return [
        x + aside,
        high + Math.max(0, share - 0.2) * (lifts[i] + aside * tilt),
        far + Math.sin(angle) * reach,
      ];
    }),
  );

  rings.slice(1).forEach((ring, i) => shardBand(mesh, random, [rings[i], ring], () => WALL[i][2]));
  mesh.face(rings[rings.length - 1], [x, -1, far], { skin: STUFF.snow, part: 0.1 });
}

const SPIRE = [
  [-0.14, 1.06, STUFF.iceDeep],
  [0.04, 0.96, STUFF.iceDeep],
  [0.11, 0.98, STUFF.ice],
  [0.28, 0.8, STUFF.ice],
  [0.46, 0.55, STUFF.ice],
  [0.64, 0.42, STUFF.ice],
  [0.83, 0.2, STUFF.snow],
  [1, 0.03, STUFF.snow],
];

export function addSpire(mesh, random, spire) {
  const { x = 0, far = 0, radius, tall, sides = 7, lean = [0, 0], thin = 0.62 } = spire;
  const turn = random() * TAU;

  const rings = SPIRE.map(([share, wide]) => {
    const driftX = x + lean[0] * share * share + spread(random, 0.07) * share * radius;
    const driftZ = far + lean[1] * share * share + spread(random, 0.07) * share * radius;

    return Array.from({ length: sides }, (_, i) => {
      const angle = (i / sides) * TAU;
      const reach = radius * wide * (1 + spread(random, 0.24));
      const along = Math.cos(angle) * reach;
      const aside = Math.sin(angle) * reach * thin;

      return [
        driftX + along * Math.cos(turn) - aside * Math.sin(turn),
        Math.max(-0.14, tall * (share + spread(random, 0.045) * wide)),
        driftZ + along * Math.sin(turn) + aside * Math.cos(turn),
      ];
    });
  });

  rings.slice(1).forEach((ring, i) => shardBand(mesh, random, [rings[i], ring], () => SPIRE[i][2]));
}
