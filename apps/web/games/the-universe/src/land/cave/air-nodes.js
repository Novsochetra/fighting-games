import { clamp } from '../../sim/core.js';
import { minus, size } from '../vectors.js';
import { LIGHT_STEP } from './cave-shape.js';
import { caveSpace, nearPart } from './field.js';

const CHUNK = 4;
const CHUNK_SIZE = CHUNK * LIGHT_STEP;
const HALF_DIAGONAL = (CHUNK_SIZE * Math.sqrt(3)) / 2;
const IN_THE_AIR = 0.4;
const IN_THE_SKIN = LIGHT_STEP * 1.8;

const spotIn = (count, id) => [
  id % count,
  Math.floor(id / count) % count,
  Math.floor(id / count ** 2),
];

function lookInChunk({ part, grid, from }, addNode) {
  for (let step = 0; step < CHUNK ** 3; step++) {
    const spot = spotIn(CHUNK, step).map((index, axis) => index + from[axis]);
    const at = grid.at(spot.map((index) => (index + 0.5) * LIGHT_STEP));
    const space = caveSpace(part, at);
    if (space < IN_THE_SKIN) {
      addNode(spot, { at, isAir: space < IN_THE_AIR });
    }
  }
}

export function openNodes(plan, grid) {
  const half = Math.ceil(plan.reach / CHUNK_SIZE) * CHUNK;
  const side = half * 2;
  const index = new Int32Array(side ** 3).fill(-1);
  const nodes = [];
  const addNode = ([i, j, layer], node) => {
    const id = ((layer + half) * side + j + half) * side + i + half;
    index[id] = nodes.length;
    nodes.push({ ...node, id });
  };

  const chunks = side / CHUNK;
  for (let chunk = 0; chunk < chunks ** 3; chunk++) {
    const from = spotIn(chunks, chunk).map((step) => step * CHUNK - half);
    const middle = grid.at(from.map((step) => (step + CHUNK / 2) * LIGHT_STEP));
    const part = nearPart(plan, middle, HALF_DIAGONAL + 6);
    if (part.rooms.length || part.tubes.length) {
      lookInChunk({ part, grid, from }, addNode);
    }
  }

  return { index, nodes, side, half };
}

export function sightOver({ index, nodes, side, half }, grid) {
  const isOpen = (spot) => {
    const [i, j, layer] = spot.map((part) => Math.floor(part / LIGHT_STEP) + half);
    const isInside = Math.min(i, j, layer) >= 0 && Math.max(i, j, layer) < side;

    return isInside && !!nodes[index[(layer * side + j) * side + i]]?.isAir;
  };

  return (from, to) => {
    const [start, end] = [grid.from(from), grid.from(to)];
    const way = minus(end, start);
    const steps = Math.max(1, Math.ceil(size(way) / (LIGHT_STEP * 0.7)));

    let shut = 0;
    for (let i = 1; i < steps && shut < 3; i++) {
      shut += isOpen(start.map((part, axis) => part + (way[axis] * i) / steps)) ? 0 : 1;
    }

    return clamp(1 - shut / 2);
  };
}
