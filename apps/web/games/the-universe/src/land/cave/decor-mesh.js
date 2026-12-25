import * as THREE from '../../vendor/three/three.module.min.js';
import { along, cross, dot, scale, unit } from '../vectors.js';
import { setLight } from './baked-light.js';
import { decorMaterial } from './decor-material.js';
import { modelOf } from './decor-models.js';

const STANDS = {
  spike: 'down',
  stump: 'up',
  rubble: 'up',
  crystal: 'out',
  mushroom: 'up',
  shelf: 'out',
};

function standOf(kind, { at, out }) {
  const up = unit(at);
  if (STANDS[kind] === 'out') {
    return out;
  }

  return STANDS[kind] === 'up' ? unit(along(up, out, 0.35)) : unit(along(scale(up, -1), out, 0.2));
}

function matrixOf(kind, spot) {
  const y = standOf(kind, spot);
  const up = unit(spot.at);
  const isLevel = Math.abs(dot(y, up)) < 0.95;
  const helper = isLevel ? up : [y[1], y[2], y[0]];
  const side = unit(cross(y, helper));
  const front = cross(side, y);
  const matrix = new THREE.Matrix4().makeBasis(
    new THREE.Vector3(...side),
    new THREE.Vector3(...y),
    new THREE.Vector3(...front),
  );
  if (kind !== 'shelf') {
    matrix.multiply(new THREE.Matrix4().makeRotationY(spot.turn));
  }

  const slim = kind === 'spike' || kind === 'stump' ? 0.75 + spot.shade * 0.5 : 1;

  return matrix
    .scale(new THREE.Vector3(spot.size * slim, spot.size, spot.size * slim))
    .setPosition(...spot.at);
}

export function decorMesh(kind, { spots, light }, { uniforms, colors }) {
  const shape = modelOf(kind);
  const mesh = new THREE.InstancedMesh(
    shape,
    decorMaterial(uniforms, kind),
    Math.max(1, spots.length),
  );
  const tints = new Float32Array(spots.length * 4);
  spots.forEach((spot, i) => {
    mesh.setMatrixAt(i, matrixOf(kind, spot));
    tints.set([...colors.lamps[spot.lamp], spot.shade], i * 4);
  });
  shape.setAttribute('iTint', new THREE.InstancedBufferAttribute(tints, 4));
  setLight(shape, light, { prefix: 'i', Attribute: THREE.InstancedBufferAttribute });
  mesh.count = spots.length;

  return mesh;
}
