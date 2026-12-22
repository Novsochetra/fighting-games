import { TAU } from '../../lib/scalar.js';
import { STUFF } from '../materials.js';
import { createMeshBuilder } from '../mesh-builder.js';
import { level } from '../shapes.js';
import { addAllStairs, addGalleries } from './temple-gallery.js';
import { addTerrace } from './temple-blocks.js';
import { redented, sidesOf } from './temple-kit.js';

const { stone, stoneDark, gold, rockDark } = STUFF;
const REACH = 0.2;

const flat = (side, points, away) => points.map(([place, y]) => side.spot(place, away, y));
const bothSides = (points) => [points, points.map(([place, y]) => [-place, y])];

const JAW = [
  [0.075, 0.27],
  [0.14, 0.34],
  [0.158, 0.44],
  [0.15, 0.56],
  [-0.15, 0.56],
  [-0.158, 0.44],
  [-0.14, 0.34],
  [-0.075, 0.27],
];
const LID = [
  [0.028, 0.464],
  [0.074, 0.45],
  [0.128, 0.466],
  [0.122, 0.494],
  [0.074, 0.502],
  [0.034, 0.49],
];
const EYE = [
  [0.03, 0.466],
  [0.074, 0.45],
  [0.128, 0.467],
  [0.074, 0.462],
];
const BROW = [
  [0.022, 0.512],
  [0.08, 0.52],
  [0.136, 0.51],
  [0.08, 0.53],
];
const LIPS = [
  [0, 0.322],
  [0.04, 0.326],
  [0.084, 0.354],
  [0.044, 0.366],
  [0, 0.36],
];
const SMILE = [
  [0, 0.339],
  [0.045, 0.342],
  [0.094, 0.358],
  [0.045, 0.35],
  [0, 0.347],
];
const EAR = [
  [0.15, 0.32],
  [0.185, 0.33],
  [0.185, 0.54],
  [0.155, 0.54],
];

function addFace(mesh, side) {
  const inside = [0, 0.45, 0];
  const draw = (points, away, skin, part = 0) =>
    mesh.face(flat(side, points, away), inside, { skin, part });
  draw(JAW, 0.03, stone, 0.12);
  draw(
    [
      [-0.17, 0.545],
      [0.17, 0.545],
      [0.16, 0.6],
      [-0.16, 0.6],
    ],
    0.045,
    gold,
    0.1,
  );

  for (const [points, away, skin] of [
    [EAR, 0.012, stoneDark],
    [LID, 0.034, gold],
    [EYE, 0.038, rockDark],
    [BROW, 0.036, stoneDark],
    [LIPS, 0.036, gold],
    [SMILE, 0.04, rockDark],
  ]) {
    bothSides(points).forEach((half) => draw(half, away, skin, 0.05));
  }

  const tip = side.spot(0, 0.075, 0.4);
  const bridge = side.spot(0, 0.034, 0.51);
  const wings = [side.spot(-0.034, 0.032, 0.392), side.spot(0.034, 0.032, 0.392)];
  wings.forEach((wing) => mesh.face([bridge, tip, wing], inside, { skin: gold, part: 0.06 }));
  mesh.face([tip, ...wings], [0, 0.6, 0], { skin: stoneDark, part: 0 });
}

export function buildFaceTower() {
  const mesh = createMeshBuilder();
  const rings = [
    redented(-0.1, REACH * 1.16),
    redented(0.18, REACH * 1.12),
    redented(0.22, REACH * 1.24),
    redented(0.25, REACH),
    redented(0.58, REACH * 0.96),
    redented(0.62, REACH * 1.08),
    redented(0.66, REACH * 0.86),
    redented(0.72, REACH * 0.84),
    redented(0.75, REACH * 0.96),
    redented(0.79, REACH * 0.64),
    redented(0.84, REACH * 0.6),
    redented(0.86, REACH * 0.7),
  ];
  const skins = [
    stoneDark,
    gold,
    stone,
    stone,
    gold,
    stone,
    stoneDark,
    gold,
    stone,
    stoneDark,
    gold,
  ];
  mesh.loft(rings, skins, 0);
  const crown = [
    [0.86, 0.13],
    [0.9, 0.12],
    [0.93, 0.07],
    [1, 0.008],
  ].map(([y, radius]) => level(y, radius, 8, TAU / 16));
  mesh.loft(crown, [stone, gold, gold], 0.05);
  sidesOf(REACH, REACH).forEach((side) => addFace(mesh, side));

  return mesh.finish();
}

export const FACES = { floor: 5, second: 15, third: 27 };

export function buildFacesBase() {
  const mesh = createMeshBuilder();
  const { floor, second, third } = FACES;
  addTerrace(mesh, { halfX: 104, halfZ: 92, low: -4, high: floor, rim: 14 });
  addGalleries(mesh, { halfX: 90, halfZ: 78, low: floor, size: 0.8, bay: 8, corners: false });
  addTerrace(mesh, { halfX: 64, halfZ: 56, low: floor, high: second, lean: 1.5, rim: 12 });
  addTerrace(mesh, { halfX: 38, halfZ: 36, low: second, high: third, lean: 2 });
  const steps = { half: 6, head: 0 };
  addAllStairs(mesh, { ...steps, halfX: 104, halfZ: 92, low: -1, high: floor, foot: 10, bands: 3 });
  addAllStairs(mesh, { ...steps, halfX: 62, halfZ: 54, low: floor, high: second, foot: 10 });

  return mesh.finish();
}
