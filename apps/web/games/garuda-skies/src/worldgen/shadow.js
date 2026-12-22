import { CELL, GRID } from '../config.js';
import { clamp } from '../lib/scalar.js';
import { blur } from './blur.js';

const BLOCK = 32;
const TALLEST = 1000;

function transposeBlock({ source, result, size }, startX, startY) {
  for (let y = startY; y < startY + BLOCK; y++) {
    for (let x = startX; x < startX + BLOCK; x++) {
      result[x * size + y] = source[y * size + x];
    }
  }
}

function transpose(source, size) {
  const result = new source.constructor(size * size);

  for (let startY = 0; startY < size; startY += BLOCK) {
    for (let startX = 0; startX < size; startX += BLOCK) {
      transposeBlock({ source, result, size }, startX, startY);
    }
  }

  return result;
}

function shadeRow({ turned, light, size, soft, drop, ratio, shiftY }, { row, sunward }, edges) {
  const mask = size - 1;
  const { edge, next } = edges;

  for (let y = 0; y < size; y++) {
    const lowY = (y + shiftY) & mask;
    const highY = (lowY + 1) & mask;
    const lowTop = Math.max(turned[sunward + lowY], edge[lowY]);
    const highTop = Math.max(turned[sunward + highY], edge[highY]);
    const shade = lowTop + (highTop - lowTop) * ratio - drop;
    next[y] = shade;
    light[row + y] = 127.5 + 127.5 * clamp((turned[row + y] - shade) / soft, -1, 1);
  }
}

// Sweeps one shadow line across the map, away from the sun, so long shadows cost the same as short.
export function sweepShadow({ surface, size, cell, sun, soft }) {
  const mask = size - 1;
  const stepX = sun.x < 0 ? -1 : 1;
  const driftY = sun.z / Math.abs(sun.x);
  const shiftY = Math.floor(driftY);
  const drop = (cell * Math.hypot(1, driftY) * sun.y) / Math.hypot(sun.x, sun.z);
  const turned = transpose(surface, size);
  const light = new Uint8Array(size * size);
  const sheet = { turned, light, size, soft, drop, shiftY, ratio: driftY - shiftY };
  let edge = new Float32Array(size).fill(-1e4);
  let next = new Float32Array(size);

  for (let i = 0; i < size + Math.ceil(TALLEST / drop); i++) {
    const row = ((-stepX * i) & mask) * size;
    const sunward = ((-stepX * i + stepX) & mask) * size;
    shadeRow(sheet, { row, sunward }, { edge, next });
    [edge, next] = [next, edge];
  }

  return transpose(light, size);
}

export const light = ({ recipe, surface }) => ({
  sunlit: sweepShadow({ surface, size: GRID, cell: CELL, sun: recipe.sun, soft: 4 }),
});

export function openness({ surface }) {
  const near = blur(surface, 3);
  const wide = blur(surface, 18);
  const open = new Uint8Array(GRID * GRID);

  for (let index = 0; index < open.length; index++) {
    const height = surface[index];
    const pit = (height - near[index]) * 0.022 + (height - wide[index]) * 0.0042;
    open[index] = 255 * clamp(0.72 + pit, 0.3, 1);
  }

  return { open };
}
