import * as THREE from '../../vendor/three/three.module.min.js';
import { CELLS, MOST_LINKS } from './shape.js';

const FACES = 6;
const FAR_FROM_ANY = -2;

function floatTexture(data, width, height) {
  const texture = new THREE.DataTexture(data, width, height, THREE.RGBAFormat, THREE.FloatType);
  texture.minFilter = texture.magFilter = THREE.NearestFilter;
  texture.needsUpdate = true;

  return texture;
}

export function cellTexture({ lists, isNear }) {
  const data = Float32Array.from(lists);
  isNear.forEach((near, cell) => {
    if (!near) {
      data[cell * MOST_LINKS] = FAR_FROM_ANY;
    }
  });

  return floatTexture(data, (CELLS * MOST_LINKS) / 4, CELLS * FACES);
}

export function linkTexture({ links }) {
  return floatTexture(
    new Float32Array(Math.max(1, links.length) * 16),
    4,
    Math.max(1, links.length),
  );
}

export function writeLinks(texture, { network, crests }) {
  network.links.forEach((link, row) => {
    const [from, to] = [network.hubs[link.from], network.hubs[link.to]];
    const { tops, life } = crests[row];
    texture.image.data.set(
      [...from.at, link.neck, ...to.at, link.length, ...tops, life, from.width, to.width, 0],
      row * 16,
    );
  });
  texture.needsUpdate = true;
}
