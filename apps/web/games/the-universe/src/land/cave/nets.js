import { dot } from '../vectors.js';
import { BLOCK, VOXEL } from './cave-shape.js';
import { caveSpace, nearPart } from './field.js';
import { gridOf } from './grid.js';
import { STEPS, crossing, sampleBlock } from './samples.js';

const CELL_SIDE = BLOCK + 1;
const BLOCK_SIZE = BLOCK * VOXEL;
const HALF_DIAGONAL = (BLOCK_SIZE * Math.sqrt(3)) / 2;
const SOFT_EDGE = 7;
const DEEP = 6;
const KEY_SPAN = 2 ** 17;
const KEY_FINE = 100;
const CELL_STEPS = [1, CELL_SIDE, CELL_SIDE * CELL_SIDE];

// blocks share the corners on their borders, so the rock is one skin and its light has no seams
function cornerId(mesh, place, grid) {
  const key = place.reduce(
    (sum, part) => sum * KEY_SPAN + Math.round(part * KEY_FINE) + KEY_SPAN / 2,
    0,
  );
  const known = mesh.known.get(key);
  if (known !== undefined) {
    return known;
  }

  const id = mesh.places.length / 3;
  mesh.known.set(key, id);
  mesh.places.push(...grid.at(place));

  return id;
}

function cornerIn(samples, cell, { mesh, grid, corner }) {
  const spot = crossing(samples, dot(cell, STEPS));
  if (!spot) {
    return -1;
  }

  const place = cell.map((index, axis) => corner[axis] + (index - 1 + spot[axis]) * VOXEL);

  return cornerId(mesh, place, grid);
}

function placeCorners(samples, where) {
  const ids = new Int32Array(CELL_SIDE ** 3);
  let id = 0;

  for (let layer = 0; layer < CELL_SIDE; layer++) {
    for (let j = 0; j < CELL_SIDE; j++) {
      for (let i = 0; i < CELL_SIDE; i++) {
        ids[id++] = cornerIn(samples, [i, j, layer], where);
      }
    }
  }

  return ids;
}

function joinCorners(samples, ids, mesh) {
  for (let layer = 1; layer <= BLOCK; layer++) {
    for (let j = 1; j <= BLOCK; j++) {
      for (let i = 1; i <= BLOCK; i++) {
        const sample = dot([i, j, layer], STEPS);
        const cell = dot([i, j, layer], CELL_STEPS);
        [0, 1, 2].forEach((axis) => faceOver(samples, { sample, axis }, { ids, cell, mesh }));
      }
    }
  }
}

function faceOver(samples, { sample, axis }, { ids, cell, mesh }) {
  const isRock = samples[sample] > 0;
  if (isRock === samples[sample + STEPS[axis]] > 0) {
    return;
  }

  const [one, other] = [CELL_STEPS[(axis + 1) % 3], CELL_STEPS[(axis + 2) % 3]];
  const [first, second, third, fourth] = [
    ids[cell - one - other],
    ids[cell - other],
    ids[cell],
    ids[cell - one],
  ];
  if (!isRock) {
    mesh.faces.push(first, second, third, first, third, fourth);
  } else {
    mesh.faces.push(first, third, second, first, fourth, third);
  }
}

// only the blocks the rock face runs through are worth a look; most of a cave is air or stone
export function skinOf(plan) {
  const grid = gridOf(plan);
  const mesh = { places: [], faces: [], known: new Map() };
  const reach = Math.ceil(plan.reach / BLOCK_SIZE);

  for (let layer = -reach; layer < reach; layer++) {
    for (let j = -reach; j < reach; j++) {
      for (let i = -reach; i < reach; i++) {
        skinBlock(plan, { mesh, grid, corner: [i, j, layer].map((index) => index * BLOCK_SIZE) });
      }
    }
  }

  return { grid, mesh };
}

function skinBlock(plan, { mesh, grid, corner }) {
  const middle = grid.at(corner.map((part) => part + BLOCK_SIZE / 2));
  const part = nearPart(plan, middle, HALF_DIAGONAL + SOFT_EDGE);
  const isEmpty = !part.rooms.length && !part.tubes.length;
  if (isEmpty || caveSpace(part, middle) < -HALF_DIAGONAL - DEEP) {
    return;
  }

  const samples = sampleBlock(part, grid, corner);
  if (samples) {
    joinCorners(samples, placeCorners(samples, { mesh, grid, corner }), mesh);
  }
}
