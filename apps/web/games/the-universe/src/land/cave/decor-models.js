import * as THREE from '../../vendor/three/three.module.min.js';
import { Rng } from '../../sim/core.js';

const { ConeGeometry, CylinderGeometry, IcosahedronGeometry, Matrix4, SphereGeometry } = THREE;

// every face stands alone, so it keeps one flat shade, as the trees and stones outside do
function joinParts(parts) {
  const places = [];
  const tips = [];

  for (const { shape, tip } of parts) {
    const flat = shape.index ? shape.toNonIndexed() : shape;
    const { array, count } = flat.attributes.position;
    for (let i = 0; i < count; i++) {
      const place = [array[i * 3], array[i * 3 + 1], array[i * 3 + 2]];
      places.push(...place);
      tips.push(tip(...place));
    }
  }

  const joined = new THREE.BufferGeometry();
  joined.setAttribute('position', new THREE.Float32BufferAttribute(places, 3));
  joined.setAttribute('aTip', new THREE.Float32BufferAttribute(tips, 1));
  joined.computeVertexNormals();

  return joined;
}

const byHeight = (_x, y) => y;

function taper(wide, { sides, bend }) {
  // this cone's top is a hair wide, as three.js leaves out half the faces of a true cone
  const shape = new CylinderGeometry(wide * 0.02, wide, 1, sides, 4, true).translate(0, 0.5, 0);
  const place = shape.attributes.position;
  for (let i = 0; i < place.count; i++) {
    const y = place.getY(i);
    const pinch = 1 - 0.45 * y * (1 - y) * 2;
    place.setX(i, place.getX(i) * pinch + bend * y * y);
    place.setZ(i, place.getZ(i) * pinch);
  }

  return shape.translate(0, -0.06, 0);
}

const spike = () =>
  joinParts([
    { shape: taper(0.17, { sides: 6, bend: 0.05 }), tip: byHeight },
    {
      shape: taper(0.11, { sides: 5, bend: -0.04 }).scale(1, 0.55, 1).translate(0.2, 0, 0.08),
      tip: byHeight,
    },
  ]);

const stump = () =>
  joinParts([
    { shape: taper(0.3, { sides: 7, bend: 0.04 }), tip: byHeight },
    {
      shape: taper(0.2, { sides: 6, bend: -0.05 }).scale(1, 0.5, 1).translate(0.34, 0, -0.1),
      tip: byHeight,
    },
  ]);

function rubble() {
  const shape = new IcosahedronGeometry(1, 0).scale(1, 0.66, 0.86);

  return joinParts([{ shape, tip: () => 0 }]);
}

function crystal() {
  const random = new Rng(9, 5);
  const parts = [];

  for (let i = 0; i < 8; i++) {
    const tall = i ? random.range(0.4, 0.82) : 1.05;
    const wide = i ? random.range(0.07, 0.13) : 0.16;
    const lean = new Matrix4()
      .makeRotationY(i * 2.4 + random.next())
      .multiply(new Matrix4().makeRotationZ(i ? random.range(0.3, 0.95) : 0.06));
    const body = new CylinderGeometry(wide, wide * 0.8, tall * 0.76, 6, 1, true);
    const point = new ConeGeometry(wide, tall * 0.24, 6, 1, true);
    body.translate(0, tall * 0.38 - 0.08, 0).applyMatrix4(lean);
    point.translate(0, tall * 0.88 - 0.08, 0).applyMatrix4(lean);
    const tip = (x, y, deep) => Math.min(1, Math.hypot(x, y, deep) / tall);
    parts.push({ shape: body, tip }, { shape: point, tip });
  }

  return joinParts(parts);
}

function cap(wide, tall) {
  return new SphereGeometry(wide, 9, 4, 0, Math.PI * 2, 0, Math.PI * 0.56).scale(1, tall / wide, 1);
}

const DOTS = [
  { turn: 0.3, down: 0.35 },
  { turn: 1.9, down: 0.85 },
  { turn: 3.4, down: 0.6 },
  { turn: 4.6, down: 1 },
  { turn: 5.6, down: 0.75 },
];

function mushroom() {
  const stands = [
    { x: 0, along: 0, big: 1 },
    { x: 0.42, along: 0.16, big: 0.56 },
    { x: -0.2, along: 0.4, big: 0.4 },
  ];

  return joinParts(
    stands.flatMap(({ x, along, big }) => [
      {
        shape: new CylinderGeometry(0.05, 0.09, 0.78, 6, 1, true)
          .translate(0, 0.36, 0)
          .scale(big, big, big)
          .translate(x, 0, along),
        tip: () => 0.12,
      },
      {
        shape: cap(0.36, 0.26).translate(0, 0.68, 0).scale(big, big, big).translate(x, 0, along),
        tip: (_x, y) => 1 - Math.max(0, y / big - 0.66) * 2.4,
      },
      ...DOTS.map(({ turn, down }) => ({
        shape: new IcosahedronGeometry(0.045, 0)
          .translate(
            Math.sin(turn) * Math.sin(down) * 0.355,
            0.68 + Math.cos(down) * 0.25,
            Math.cos(turn) * Math.sin(down) * 0.355,
          )
          .scale(big, big, big)
          .translate(x, 0, along),
        tip: () => 1.15,
      })),
    ]),
  );
}

function shelf() {
  const plates = [
    { up: 0, big: 1 },
    { up: 0.34, big: 0.7 },
    { up: -0.3, big: 0.55 },
  ];

  return joinParts(
    plates.map(({ up, big }) => ({
      shape: cap(0.5, 0.16)
        .rotateX(Math.PI / 2)
        .scale(big, big, big)
        .translate(up * 0.4, 0, up),
      tip: (x, y) => Math.min(1, Math.hypot(x, y) / (0.5 * big)),
    })),
  );
}

const MODELS = { spike, stump, rubble, crystal, mushroom, shelf };

export const modelOf = (kind) => MODELS[kind]();
