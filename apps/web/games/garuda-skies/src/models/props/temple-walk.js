import { STUFF } from '../materials.js';
import { createMeshBuilder } from '../mesh-builder.js';
import { square } from '../shapes.js';
import { addStairs } from './temple-blocks.js';
import { extrude, frameAt, moved, sidesOf } from './temple-kit.js';

const { stone, stoneDark, gold, rockDark } = STUFF;

// Metres of one length of walk; a causeway is several laid end to end along x.
export const WALK_LONG = 42;
const HALF = 9;
const AROUND = [0, -40, 0];

function addRail(mesh, { from, upto, away, posts }) {
  const frame = frameAt({ east: true });
  const body = [
    [away - 0.8, 1.5, stone],
    [away - 0.8, 2.9, gold],
    [away + 0.8, 2.9, stone],
    [away + 0.8, 1.5, stone],
  ];
  extrude(mesh, frame, { from, upto, line: body, core: [away, 2.2], part: 0.05 });

  for (let i = 0; i < posts; i++) {
    const x = from + ((i + 0.5) / posts) * (upto - from);
    mesh.loft([moved(square(0, 0.8), x, away), moved(square(1.5, 0.8), x, away)], [stoneDark], 0);
  }
}

export function buildWalk() {
  const mesh = createMeshBuilder();
  const half = WALK_LONG / 2;
  const frame = frameAt({ east: true });
  const line = [
    [HALF, -13, stoneDark],
    [HALF, -4, stone],
    [HALF, -0.9, gold],
    [HALF + 0.7, -0.9, gold],
    [HALF + 0.7, 0, stone],
    [2.2, 0, gold],
    [-2.2, 0, stone],
    [-HALF - 0.7, 0, gold],
    [-HALF - 0.7, -0.9, gold],
    [-HALF, -0.9, stone],
    [-HALF, -4, stoneDark],
    [-HALF, -13, stoneDark],
  ];
  extrude(mesh, frame, { from: -half, upto: half, line, core: [0, -6] });

  for (const side of [-1, 1]) {
    addRail(mesh, { from: -half, upto: half, away: side * (HALF - 0.4), posts: 6 });
  }

  return mesh.finish();
}

export function buildLanding() {
  const mesh = createMeshBuilder();
  mesh.loft([square(-4, 9, 16), square(0.3, 9, 16)], [stone], 0);
  mesh.face(square(0.3, 9, 16), AROUND, { skin: gold, part: -0.04 });

  for (const side of sidesOf(9, 16).slice(2)) {
    addStairs(mesh, side, { half: 6, low: -4, high: 0.3, foot: 8, head: 0, bands: 4 });
  }

  return mesh.finish();
}

const HOOD = [
  [0.22, 0],
  [0.62, 0.3],
  [0.98, 0.42],
  [0.8, 0.56],
  [0.76, 0.78],
  [0.5, 0.72],
  [0.38, 0.96],
  [0.2, 0.86],
  [0, 1.12],
];

export function buildNaga() {
  const mesh = createMeshBuilder();
  const outline = [
    ...HOOD,
    ...HOOD.slice(0, -1)
      .reverse()
      .map(([wide, y]) => [-wide, y]),
  ];
  const at = ([wide, y], x) => [x + y * 1.2 - Math.max(0, y - 0.6) * 2, y * 9, wide * 5.4];
  const front = outline.map((point) => at(point, 1.2));
  const back = outline.map((point) => at(point, 0));

  for (let i = 0; i < outline.length; i++) {
    const next = (i + 1) % outline.length;
    mesh.face([front[i], front[next], [1.8, 4, 0]], [-9, 4, 0], { skin: gold, part: 0.08 });
    mesh.face([back[i], back[next], [0, 4, 0]], [9, 4, 0], { skin: stone, part: 0 });
  }

  mesh.loft(
    [moved(square(-1, 1.1), -5, 0), moved(square(3, 1.1), -4, 0), moved(square(5, 1.4), 0, 0)],
    [stone, gold],
    0,
  );

  return mesh.finish();
}

function addArch(mesh, x, side) {
  const face = side * 9.3;
  const outline = [
    [-4.6, -14],
    [-4.6, -7],
    [-2.6, -4],
    [0, -2.4],
    [2.6, -4],
    [4.6, -7],
    [4.6, -14],
  ].map(([left, y]) => [x + left, y, face]);
  mesh.face(outline, [x, -6, 0], { skin: rockDark, part: 0 });
}

export function buildBridge() {
  const mesh = createMeshBuilder();
  const frame = frameAt({ east: true });
  const half = 72;
  const line = [
    [9, -14, stone],
    [9, -1.6, gold],
    [9.8, -1.6, gold],
    [9.8, 0, stone],
    [-9.8, 0, gold],
    [-9.8, -1.6, gold],
    [-9, -1.6, stone],
    [-9, -14, stone],
  ];
  extrude(mesh, frame, { from: -half, upto: half, line, core: [0, -7] });

  for (const side of [-1, 1]) {
    addRail(mesh, { from: -half, upto: half, away: side * 8.8, posts: 18 });
    for (let i = -4; i <= 4; i++) {
      addArch(mesh, i * 14, side);
    }
  }

  return mesh.finish();
}
