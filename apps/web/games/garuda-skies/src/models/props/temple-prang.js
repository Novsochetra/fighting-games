import { TAU } from '../../lib/scalar.js';
import { STUFF } from '../materials.js';
import { createMeshBuilder } from '../mesh-builder.js';
import { level } from '../shapes.js';
import { redented, sidesOf } from './temple-kit.js';

const { stone, stoneDark, gold, rockDark } = STUFF;

// Where each tier begins and how wide it is, for a tower one unit tall: the curve of a lotus bud.
const LOFTY = [
  [0.3, 0.176],
  [0.388, 0.176],
  [0.471, 0.169],
  [0.549, 0.157],
  [0.621, 0.141],
  [0.687, 0.122],
  [0.747, 0.101],
  [0.801, 0.079],
  [0.849, 0.057],
  [0.888, 0.036],
];
const LOWLY = [
  [0.34, 0.2],
  [0.462, 0.196],
  [0.575, 0.18],
  [0.678, 0.154],
  [0.768, 0.12],
  [0.842, 0.08],
  [0.9, 0.042],
];

function addPoints(mesh, { y, radius, tall }) {
  for (const side of sidesOf(radius, radius)) {
    for (const [place, away, share] of [
      [0, 0, 1.3],
      [-0.4, 0, 0.8],
      [0.4, 0, 0.8],
      [-0.76, -0.18, 1],
      [0.76, -0.18, 1],
    ]) {
      const middle = place * radius;
      const wide = radius * 0.1;
      const corners = [
        side.spot(middle - wide, away * radius, y),
        side.spot(middle + wide, away * radius, y),
        side.spot(middle, away * radius - radius * 0.05, y + tall * share),
      ];
      mesh.face(corners, [0, y, 0], { skin: gold, part: 0.05 });
    }
  }
}

function addTiers(mesh, tiers) {
  for (let i = 0; i + 1 < tiers.length; i++) {
    const [y, radius] = tiers[i];
    const [top, inner] = tiers[i + 1];
    const tall = top - y;
    const rings = [
      redented(y, radius * 0.93),
      redented(y + tall * 0.54, radius * 0.94),
      redented(y + tall * 0.68, radius * 1.05),
      redented(y + tall * 0.8, radius * 1.03),
      redented(top, inner * 0.93),
    ];
    mesh.loft(rings, [stone, gold, stone, stoneDark], 0);
    addPoints(mesh, { y: y + tall * 0.78, radius: radius * 1.02, tall: tall * 0.58 });
  }
}

function addCrown(mesh, y, radius) {
  const tall = 1 - y;
  const rings = [
    [0, 1],
    [0.2, 1.5],
    [0.34, 1.1],
    [0.5, 1.24],
    [0.68, 0.74],
    [1, 0.08],
  ].map(([share, wide]) => level(y + tall * share, radius * wide, 8, TAU / 16));
  mesh.loft(rings, [gold, stone, gold, gold, gold], 0.06);
}

function addPorch(mesh, side, { half, away, wall, roof }) {
  const at = (place, out, y) => side.spot(place, out, y);
  const inside = [0, wall, 0];

  for (const edge of [-1, 1]) {
    const cheek = [at(edge * half, 0, 0), at(edge * half, away, 0)];
    const top = [at(edge * half, away, wall), at(edge * half, 0, wall)];
    mesh.face([...cheek, ...top], inside, { skin: stone, part: 0 });
    const eave = [at(edge * half * 1.15, 0, wall), at(edge * half * 1.15, away, wall)];
    const ridge = [at(0, away, wall + roof), at(0, 0, wall + roof)];
    mesh.face([...eave, ...ridge], [0, 0, 0], { skin: stoneDark, part: 0.03 });
  }

  const front = [
    at(-half, away, 0),
    at(half, away, 0),
    at(half, away, wall),
    at(-half, away, wall),
  ];
  const door = [
    at(-half * 0.45, away * 1.02, 0),
    at(half * 0.45, away * 1.02, 0),
    at(half * 0.45, away * 1.02, wall * 0.82),
    at(-half * 0.45, away * 1.02, wall * 0.82),
  ];
  mesh.face(front, inside, { skin: stone, part: 0.03 });
  mesh.face(door, inside, { skin: rockDark, part: 0 });

  const gable = [
    [-half * 1.25, wall],
    [-half * 1.1, wall + roof * 0.5],
    [0, wall + roof * 1.3],
    [half * 1.1, wall + roof * 0.5],
    [half * 1.25, wall],
  ];
  mesh.face(
    gable.map(([place, y]) => at(place, away * 1.03, y)),
    inside,
    { skin: gold, part: 0.06 },
  );
}

function addBody(mesh, [top, radius], porches) {
  const rings = [
    redented(0, radius * 1.12),
    redented(top * 0.1, radius * 1.12),
    redented(top * 0.16, radius * 0.96),
    redented(top * 0.84, radius * 0.94),
    redented(top * 0.93, radius * 1.12),
    redented(top, radius * 0.86),
  ];
  mesh.loft(rings, [stone, gold, stone, gold, stone], 0);

  for (const side of sidesOf(radius * 0.94, radius * 0.94)) {
    for (const [half, away, wall] of porches) {
      const porch = { half: radius * half, away: radius * away, wall: top * wall };
      addPorch(mesh, side, { ...porch, roof: top * wall * 0.42 });
    }
  }
}

function buildTower(tiers, porches) {
  const mesh = createMeshBuilder();
  addBody(mesh, tiers[0], porches);
  addTiers(mesh, tiers);
  addCrown(mesh, ...tiers[tiers.length - 1]);

  return mesh.finish();
}

export const buildPrang = () =>
  buildTower(LOFTY, [
    [0.52, 0.34, 0.72],
    [0.38, 0.72, 0.52],
  ]);

export const buildSmallPrang = () => buildTower(LOWLY, [[0.46, 0.36, 0.66]]);
