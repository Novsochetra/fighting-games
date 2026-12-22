import { PUFF_CELL, PUFF_GRID, TILE } from '../config.js';
import { clamp, wrap } from '../lib/scalar.js';

const WIND = [5, -2];
const MASK = PUFF_GRID - 1;

export const driftAt = (time) => WIND.map((pace) => wrap(pace * time, TILE));

export function mistAt({ tops, base }, eye, drift) {
  const depth = eye[1] - base;
  if (depth <= 0) {
    return 0;
  }

  const column = Math.round((eye[0] + drift[0]) / PUFF_CELL) & MASK;
  const row = Math.round((eye[2] + drift[1]) / PUFF_CELL) & MASK;
  const top = tops[row * PUFF_GRID + column];

  return top > depth ? clamp((top - depth) / 60, 0, 0.8) : 0;
}
