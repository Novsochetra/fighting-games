import { clamp } from '../../sim/core.js';
import { cross, minus, scale, size, unit } from '../vectors.js';
import { VOXEL } from './cave-shape.js';
import { skinOf } from './nets.js';

const FROST_DEEP = 40;
const CREASE = 1.5;

function sumOverFaces({ places, faces }) {
  const normals = new Float32Array(places.length);
  const pulls = new Float32Array(places.length);
  const counts = new Float32Array(places.length / 3);
  const placeOf = (id) => [places[id * 3], places[id * 3 + 1], places[id * 3 + 2]];

  for (let i = 0; i < faces.length; i += 3) {
    const ids = [faces[i], faces[i + 1], faces[i + 2]];
    const spots = ids.map(placeOf);
    const out = cross(minus(spots[1], spots[0]), minus(spots[2], spots[0]));
    ids.forEach((id, corner) => {
      const [next, last] = [spots[(corner + 1) % 3], spots[(corner + 2) % 3]];
      counts[id] += 2;
      for (let axis = 0; axis < 3; axis++) {
        normals[id * 3 + axis] += out[axis];
        pulls[id * 3 + axis] += next[axis] + last[axis] - 2 * spots[corner][axis];
      }
    });
  }

  return { normals, pulls, counts };
}

// a corner whose neighbours stand out in front of it lies in a crease, where less light comes in
function shapeOf(mesh) {
  const { normals, pulls, counts } = sumOverFaces(mesh);
  const creases = new Float32Array(counts.length);

  counts.forEach((count, id) => {
    const out = unit(Array.from(normals.subarray(id * 3, id * 3 + 3)));
    const pull = scale(Array.from(pulls.subarray(id * 3, id * 3 + 3)), 1 / (count || 1));
    const inward = pull[0] * out[0] + pull[1] * out[1] + pull[2] * out[2];
    normals.set(out, id * 3);
    creases[id] = clamp(1 - (CREASE * inward) / VOXEL, 0.35, 1.25);
  });

  return { normals, creases };
}

export function skinWithDepth(plan, { land, frostAt }) {
  const { grid, mesh } = skinOf(plan);
  const places = Float32Array.from(mesh.places);
  const depths = new Float32Array(places.length / 3);
  const frosts = new Float32Array(depths.length);

  depths.forEach((_, id) => {
    const at = [places[id * 3], places[id * 3 + 1], places[id * 3 + 2]];
    depths[id] = land(unit(at)) - size(at);
    frosts[id] = depths[id] < FROST_DEEP ? frostAt(unit(at)) : 0;
  });

  return {
    grid,
    skin: { places, depths, frosts, faces: Uint32Array.from(mesh.faces), ...shapeOf(mesh) },
  };
}
